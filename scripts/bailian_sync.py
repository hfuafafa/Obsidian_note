#!/usr/bin/env python3
"""阿里云百炼 Knowledge(RAG) 知识库同步与发布工具（唯一允许调用百炼的入口，见 .codebuddy/rules/50-bailian-sync.md）。

只读命令（无云端副作用）：
  list                               列出业务空间下的全部知识索引
  pull                               把现有知识库（索引元数据 + 文档清单 + 全部切片）镜像到本地
  check                              发布前门禁：frontmatter / 禁用词 / 证据链 / 受众越界 / 双链
  build                              由 知识库/ 生成 发布包/对外 与 发布包/内部 两套 md
  retrieve <index_id> <query>        对指定索引做一次检索
云端写操作（必须先获得用户批准，R6.2）：
  push --scope 对外|内部 [--dry-run]  上传发布包到数据中心并新建索引（默认 dry-run）

密钥只从 config.json 读取（兼容非严格 JSON 写法），绝不打印、不写入任何产物。
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import re
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config.json"
MIRROR_DIR = ROOT / "百炼原库镜像"
KB_DIR = ROOT / "知识库"
RELEASE_DIR = ROOT / "发布包"
OLD_INDEX_ID = "flpbhn6uqk"  # 线上旧索引，R5.3：只读

FORBIDDEN_TERMS = ["海思", "hisilicon", "hi351", "hi352", "hi353", "hi355", "hi356", "hi359", "hi340"]
AUDIENCES = ("终端用户", "B端客户", "FAE")
STATUSES = ("已核实", "待核实", "冲突待裁决")
LEVELS = ("A", "B", "C", "D")
# R4.7：终端用户小节禁止出现的调试/内部痕迹
USER_SECTION_BANNED = [r"\bcat\b", r"\bls\b", r"\badb\b", r"\bssh\b", r"\bshell\b", r"串口", r"/mnt/", r"/etc/",
                       r"/proc/", r"/sys/", r"app_cmd", r"debug\.ini", r"产测", r"产线", r"kp2pshell", r"刷固件", r"刷机"]
DEBUG_HINT = re.compile(r"cat\s+/|ls\s+/|/mnt/|/etc/|/proc/|app_cmd|debug\.ini|串口|kp2pshell", re.I)
# R5.7：会进入对外发布包的卡片，其非 FAE 小节不得出现真实命令或内部路径
LEAK_HINT = re.compile(r"cat\s+/|ls\s+/|/mnt/|/etc/|/proc/|/sys/|app_cmd|debug\.ini|kp2pshell|myget|\\\\192\.168\.", re.I)
DEVICE_ID = re.compile(r"(?<![\d.\-/:])\d{9,13}(?![\d.\-])")

_session = requests.Session()


# --------------------------------------------------------------------------- config
class ConfigError(RuntimeError):
    pass


def load_config(path: Path = CONFIG) -> dict:
    """容错读取 config.json。原文件写作 {"bailian": "key": "sk-..."} 且 URL 含空格，不是合法 JSON，
    这里用正则提取，不改动用户原文件。"""
    if not path.exists():
        raise ConfigError(f"未找到 {path}")
    raw = path.read_text(encoding="utf-8-sig")
    key_m = re.search(r"(sk-[A-Za-z0-9_.\-]{20,})", raw)
    host_m = re.search(r"https:\s*//([A-Za-z0-9\-]+\.cn-beijing\.maas\.aliyuncs\.com)", raw)
    if not key_m or not host_m:
        raise ConfigError("config.json 中未解析出 API Key 或业务空间域名")
    host = host_m.group(1)
    return {"api_key": key_m.group(1), "base_url": f"https://{host}", "workspace_id": host.split(".")[0]}


def _headers(api_key: str) -> dict:
    return {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}


def _check(resp: requests.Response, what: str) -> dict:
    try:
        body = resp.json()
    except ValueError:
        raise RuntimeError(f"{what}: HTTP {resp.status_code} 非 JSON 响应") from None
    if resp.status_code == 401:
        raise RuntimeError(f"{what}: 鉴权失败（InvalidApiKey），请检查 config.json 的 Key")
    code = str(body.get("code", ""))
    status = body.get("status", body.get("status_code", 200))
    if resp.status_code >= 400 or code not in ("Success", "") or (isinstance(status, int) and status != 200):
        rid = body.get("request_id", body.get("requestId"))
        raise RuntimeError(f"{what}: code={code} status={status} message={body.get('message')} request_id={rid}")
    return body


# --------------------------------------------------------------------------- api
class Bailian:
    def __init__(self, cfg: dict):
        self.key = cfg["api_key"]
        self.base = cfg["base_url"]
        self.workspace = cfg["workspace_id"]

    def get(self, path: str, params: dict | None = None) -> dict:
        return _check(_session.get(self.base + path, params=params, headers=_headers(self.key), timeout=60), f"GET {path}")

    def post(self, path: str, body: dict) -> dict:
        return _check(_session.post(self.base + path, json=body, headers=_headers(self.key), timeout=120), f"POST {path}")

    # -- 知识库
    def list_indices(self) -> list[dict]:
        rows, page = [], 1
        while True:
            data = self.get("/api/v1/indices/rag/index/list", {"page_number": page, "page_size": 100})["data"]
            rows.extend(data.get("rows") or [])
            if page * 100 >= int(data.get("total_count", 0)) or not data.get("rows"):
                return rows
            page += 1

    def list_documents(self, index_id: str) -> list[dict]:
        rows, page = [], 1
        while True:
            data = self.get("/api/v1/indices/rag/index/files", {"index_id": index_id, "page_number": page, "page_size": 100})["data"]
            rows.extend(data.get("rows") or [])
            if page * 100 >= int(data.get("total_count", 0)) or not data.get("rows"):
                return rows
            page += 1

    def list_chunks(self, index_id: str, doc_id: str | None = None) -> list[dict]:
        nodes, page = [], 1
        while True:
            body = {"indexId": index_id, "pageNum": page, "pageSize": 100}
            if doc_id:
                body["docId"] = doc_id
            data = self.post("/api/v1/indices/rag/index/chunklist", body)["data"]
            batch = data.get("nodes") or []
            nodes.extend(batch)
            if page * 100 >= int(data.get("total", 0)) or not batch:
                return nodes
            page += 1

    def retrieve(self, index_id: str, query: str, top_k: int = 5) -> list[dict]:
        body = self.post("/api/v1/indices/rag/index/retrieve", {"index_id": index_id, "query": query, "top_k": top_k})
        return (body.get("data") or {}).get("nodes") or []

    # -- 数据中心
    def list_categories(self) -> list[dict]:
        out, token = [], None
        while True:
            body = {"type": "UNSTRUCTURED", "maxResult": 100}
            if token:
                body["nextToken"] = token
            data = self.post("/api/v1/connector/dash/listCategory", body)["data"]
            out.extend(data.get("categoryList") or [])
            if not data.get("hasNext") or not data.get("nextToken"):
                return out
            token = data["nextToken"]

    def list_files(self, category_id: str) -> list[dict]:
        out, token = [], None
        while True:
            body = {"categoryId": category_id, "maxResult": 100}
            if token:
                body["nextToken"] = token
            data = self.post("/api/v1/connector/dash/listFile", body)["data"]
            out.extend(data.get("fileList") or [])
            if not data.get("hasNext") or not data.get("nextToken"):
                return out
            token = data["nextToken"]

    def describe_file(self, file_id: str) -> dict:
        return self.post("/api/v1/connector/dash/describeFile", {"fileId": file_id})["data"]

    def upload_file(self, category_id: str, name: str, content: bytes, parser: str = "DOCMIND_DIGITAL") -> str:
        """三步上传：申请租约 → PUT OSS → 注册文件。返回 fileId。"""
        size = str(len(content))
        md5_hex = hashlib.md5(content).hexdigest()
        lease_body = {"category": category_id, "fileName": name, "sizeBytes": size, "contentMd5": md5_hex}
        try:
            lease = self.post("/api/v1/connector/dash/applyFileUploadLease", lease_body)["data"]
        except RuntimeError:
            # 文档示例为 hex，字段说明为 Base64；hex 被拒时回退 Base64
            lease_body["contentMd5"] = base64.b64encode(bytes.fromhex(md5_hex)).decode()
            lease = self.post("/api/v1/connector/dash/applyFileUploadLease", lease_body)["data"]
        param = lease["param"]
        put = requests.put(param["url"], data=content, headers=param.get("headers") or {}, timeout=300)
        if put.status_code >= 300:
            raise RuntimeError(f"OSS PUT 失败：HTTP {put.status_code}（文件 {name}）")
        add_body = {"leaseId": lease["leaseId"], "category": category_id, "categoryType": "UNSTRUCTURED", "parser": parser}
        return self.post("/api/v1/connector/dash/addFile", add_body)["data"]["fileId"]

    def create_index(self, name: str, description: str, doc_ids: list[str]) -> dict:
        if name == "knowledge base":
            raise RuntimeError("禁止使用旧索引名称（R5.3）")
        body = {
            "name": name, "description": description, "structureType": "unstructured", "sinkType": "DEFAULT",
            "sourceType": "DATA_CENTER_FILE", "dataSources": [{"sourceType": "DATA_CENTER_FILE"}],
            "embeddingModelName": "text-embedding-v4", "rerankModelName": "qwen3-rerank",
            "chunkMode": "h2", "chunkSize": 800, "overlapSize": 100, "docIds": doc_ids,
        }
        return self.post("/api/v1/indices/rag/index/create_v2", body)["data"]


# --------------------------------------------------------------------------- helpers
def safe_name(name: str, maxlen: int = 80) -> str:
    s = re.sub(r'[\\/:*?"<>|\r\n\t]+', "_", str(name)).strip(" .")
    return (s or "unnamed")[:maxlen]


def dump_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")


def chunks_to_markdown(doc: dict, chunks: list[dict]) -> str:
    """按文档内顺序把切片拼回可读 Markdown；原始换行无法还原，文首注明。"""
    def order(c):
        md = c.get("metadata") or {}
        return (int(md.get("_chunk_id", 0) or 0), int(md.get("_block_id", 0) or 0))

    lines = ["---", f"doc_id: {doc.get('doc_id', '')}", f"doc_name: {doc.get('doc_name', '')}",
             f"doc_type: {doc.get('doc_type', '')}", f"status: {doc.get('status', '')}",
             f"category: {doc.get('categoryName', '')}", f"chunk_count: {len(chunks)}",
             "source: 阿里云百炼知识库切片回拼（非原始文件）", "---", "", f"# {doc.get('doc_name', '')}", "",
             "> 本文由百炼切片按顺序回拼得到，用于离线比对；引用时以切片原文为准。", ""]
    last_title = None
    for c in sorted(chunks, key=order):
        md = c.get("metadata") or {}
        title = md.get("hier_title") or md.get("title") or ""
        text = (c.get("text") or md.get("content") or "").strip()
        if not text:
            continue
        if title and title != last_title:
            lines += [f"## {title.strip()}", ""]
            last_title = title
        lines += [text, "", f"<!-- chunk {md.get('_chunk_id', '?')} -->", ""]
    return "\n".join(lines)


# --------------------------------------------------------------------------- frontmatter
def parse_frontmatter(text: str) -> tuple[dict, str]:
    """极简 YAML：标量、[a, b] 行内列表、块列表（- item）。返回 (fm, 去掉 frontmatter 的正文)。"""
    m = re.match(r"^\ufeff?---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        return {}, text
    fm: dict = {}
    lines = m.group(1).splitlines()
    i = 0
    while i < len(lines):
        km = re.match(r"^([A-Za-z_]+):\s*(.*)$", lines[i])
        if not km:
            i += 1
            continue
        key, val = km.group(1), km.group(2).strip()
        if val == "":
            items = []
            i += 1
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:].strip())
                i += 1
            fm[key] = items
            continue
        if val.startswith("[") and val.endswith("]"):
            fm[key] = [v.strip() for v in val[1:-1].split(",") if v.strip()]
        else:
            fm[key] = val.strip("'\"")
        i += 1
    return fm, m.group(2)


def split_sections(body: str) -> dict[str, str]:
    """按二级标题切分正文。"""
    secs: dict[str, str] = {}
    parts = re.split(r"^## (.+?)\s*$", body, flags=re.M)
    for j in range(1, len(parts), 2):
        secs[parts[j].strip()] = parts[j + 1]
    return secs


# --------------------------------------------------------------------------- list / pull
def cmd_list(b: Bailian, args) -> None:
    rows = b.list_indices()
    print(f"业务空间 {b.workspace} 共 {len(rows)} 个知识索引：")
    for r in rows:
        docs = r.get("docIds") or r.get("categoryIds") or []
        print(f"- id={r.get('id')}  name={r.get('name')}  type={r.get('dataType')}  chunk={r.get('chunkSize')}/{r.get('overlapSize')}"
              f"  rerank={r.get('rerankModelName')}  embedding={r.get('embeddingModelName')}  sources={len(docs)}")
        if r.get("description"):
            print(f"    描述：{r['description']}")
    if args.json:
        dump_json(MIRROR_DIR / "indices.json", rows)
        print(f"已写入 {MIRROR_DIR / 'indices.json'}")


def cmd_pull(b: Bailian, args) -> None:
    out = args.out or MIRROR_DIR
    out.mkdir(parents=True, exist_ok=True)
    indices = b.list_indices()
    dump_json(out / "indices.json", indices)
    print(f"[1/4] 索引 {len(indices)} 个 -> {out / 'indices.json'}")
    try:
        cats = b.list_categories()
        dump_json(out / "categories.json", cats)
        print(f"[2/4] 类目 {len(cats)} 个 -> {out / 'categories.json'}")
    except Exception as e:
        cats = []
        print(f"[2/4] 类目列表失败（不影响文档/切片镜像）：{e}")

    summary, failures = [], 0
    for idx in indices:
        iid = idx["id"]
        idx_dir = out / safe_name(f"{idx.get('name') or iid}")
        docs = b.list_documents(iid)
        dump_json(idx_dir / "_documents.json", docs)
        (idx_dir / "_index.json").write_text(json.dumps(idx, ensure_ascii=False, indent=2), encoding="utf-8")
        doc_dir = idx_dir / "docs"
        doc_dir.mkdir(parents=True, exist_ok=True)
        total_chunks, failed = 0, []
        print(f"[3/4] 索引「{idx.get('name')}」文档 {len(docs)} 个，开始拉取切片…")
        for n, d in enumerate(docs, 1):
            did = d.get("doc_id")
            try:
                chunks = b.list_chunks(iid, did)
            except Exception as e:
                failed.append({"doc_id": did, "doc_name": d.get("doc_name"), "error": str(e)})
                print(f"    ! {d.get('doc_name')} 切片拉取失败：{e}")
                continue
            total_chunks += len(chunks)
            stem = safe_name(d.get("doc_name") or did)
            dump_json(doc_dir / f"{stem}.chunks.json", chunks)
            (doc_dir / f"{stem}.md").write_text(chunks_to_markdown(d, chunks), encoding="utf-8")
            if n % 20 == 0 or n == len(docs):
                print(f"    {n}/{len(docs)} 文档，累计切片 {total_chunks}")
            time.sleep(0.05)
        if failed:
            dump_json(idx_dir / "_failed.json", failed)
        failures += len(failed)
        summary.append({"index_id": iid, "name": idx.get("name"), "documents": len(docs), "chunks": total_chunks,
                        "failed": len(failed), "dir": str(idx_dir.relative_to(ROOT))})
        print(f"    完成：切片 {total_chunks}，失败 {len(failed)} -> {idx_dir}")

    file_rows = []
    for c in cats:
        try:
            for f in b.list_files(c["categoryId"]):
                file_rows.append({**f, "categoryName": c.get("categoryName")})
        except Exception as e:
            print(f"    ! 类目 {c.get('categoryName')} 文件列表失败：{e}")
    if file_rows:
        dump_json(out / "datacenter_files.json", file_rows)
    dump_json(out / "_summary.json", {"pulled_at": time.strftime("%Y-%m-%d %H:%M:%S"), "workspace": b.workspace, "indices": summary})
    print(f"[4/4] 镜像完成：{out}  数据中心文件 {len(file_rows)} 个")
    for s in summary:
        print(f"    - {s['name']}: 文档 {s['documents']} / 切片 {s['chunks']} / 失败 {s['failed']}")
    if failures:
        sys.exit(2)


def cmd_retrieve(b: Bailian, args) -> None:
    nodes = b.retrieve(args.index_id, args.query, args.top_k)
    print(f"命中 {len(nodes)} 条：")
    for n in nodes:
        md = n.get("metadata") or {}
        print(f"- score={float(n.get('score') or 0):.4f}  doc={md.get('doc_name')}  chunk={md.get('_chunk_id')}  title={md.get('hier_title')}")
        print(f"    {(n.get('text') or '')[:300]}")


# --------------------------------------------------------------------------- check
def iter_kb_files() -> list[Path]:
    return sorted(p for p in KB_DIR.rglob("*.md") if "99-模板" not in p.as_posix()) if KB_DIR.exists() else []


def load_cards() -> list[tuple[Path, dict, str, dict]]:
    cards = []
    for f in iter_kb_files():
        fm, body = parse_frontmatter(f.read_text(encoding="utf-8-sig"))
        cards.append((f, fm, body, split_sections(body)))
    return cards


def cmd_check(args) -> int:
    errors, warnings = [], []
    cards = load_cards()
    ids: dict[str, list[str]] = {}
    stems = {p.stem for p in KB_DIR.rglob("*.md")} if KB_DIR.exists() else set()
    for f, fm, body, secs in cards:
        rel = f.relative_to(ROOT).as_posix()
        low = body.lower()
        for t in FORBIDDEN_TERMS:
            if t in low:
                errors.append(f"{rel}: 含禁用词「{t}」（R1.5）")
        if not fm:
            warnings.append(f"{rel}: 缺少 frontmatter（非卡片文档）")
            continue
        for req in ("id", "title", "category", "audience", "severity", "status", "evidence_level", "updated"):
            if not fm.get(req):
                errors.append(f"{rel}: frontmatter 缺少 {req}（R2.4）")
        if fm.get("id"):
            ids.setdefault(str(fm["id"]), []).append(rel)
        aud = [a for a in (fm.get("audience") or []) if a]
        for a in aud:
            if a not in AUDIENCES:
                errors.append(f"{rel}: 非法受众「{a}」（R2.6）")
        status, level = fm.get("status"), str(fm.get("evidence_level") or "").upper()
        if status not in STATUSES:
            errors.append(f"{rel}: 非法 status「{status}」")
        if level not in LEVELS:
            errors.append(f"{rel}: 非法 evidence_level「{fm.get('evidence_level')}」")
        ev = fm.get("evidence") or []
        if status == "已核实" and (level not in ("A", "B") or not ev):
            errors.append(f"{rel}: status=已核实 但等级为 {level} 或无 evidence（R2.7）")
        if level == "D" and status != "待核实":
            errors.append(f"{rel}: D 级内容 status 必须为 待核实（R2.7）")
        if status != "冲突待裁决" and level in ("A", "B") and not ev:
            errors.append(f"{rel}: {level} 级但未列 evidence")
        # 受众与小节一致（R4.6 / R4.7 / R1.4）
        for a, head in (("终端用户", "终端用户"), ("B端客户", "B端客户"), ("FAE", "FAE")):
            if a != "终端用户" and str(fm.get("category", ""))[:2] in ("00", "15", "16"):
                continue  # 案例库与台账本身面向 B 端客户与 FAE，不强制单列对应小节
            has = next((k for k in secs if k.startswith(head)), None)
            if a in aud and not has:
                errors.append(f"{rel}: audience 含「{a}」但没有对应小节（R4.6）")
            if a not in aud and has:
                warnings.append(f"{rel}: 有「{has}」小节但 audience 未包含「{a}」")
        user_sec = next((v for k, v in secs.items() if k.startswith("终端用户")), "")
        for pat in USER_SECTION_BANNED:
            if re.search(pat, user_sec):
                errors.append(f"{rel}: 终端用户小节含调试/内部内容「{pat}」（R4.7）")
        fae_sec = "\n".join(v for k, v in secs.items() if k.startswith("FAE"))
        public = "\n".join(v for k, v in secs.items() if not k.startswith("FAE") and not k.startswith("来源与证据"))
        for hit in set(DEVICE_ID.findall(public)):
            if hit not in fae_sec:
                errors.append(f"{rel}: 非 FAE 小节出现疑似设备 ID「{hit}」（R1.4）")
        dbg = LEAK_HINT.search(public)
        if dbg and ({"终端用户", "B端客户"} & set(aud)) and not rel.startswith("知识库/00-总览/"):
            errors.append(f"{rel}: 非 FAE 小节出现调试命令/内部路径「{dbg.group(0)}」，会进入对外发布包（R5.7）")
        if DEBUG_HINT.search(user_sec):
            errors.append(f"{rel}: 终端用户小节疑似含调试命令（R4.7）")
        if "变更记录" not in secs:
            errors.append(f"{rel}: 缺少「变更记录」小节（R4.5）")
        # 数据风险动作提示（R4.9）
        risky = re.search(r"格式化|恢复出厂|删除录像|删除设备|刷写|刷入", public)
        if risky and "⚠️" not in public:
            warnings.append(f"{rel}: 含数据风险动作「{risky.group(0)}」但未见 ⚠️ 提示（R4.9）")
        for link in re.findall(r"\[\[([^\]|#]+)", body):
            target = link.strip()
            if target not in stems and not (KB_DIR / f"{target}.md").exists():
                warnings.append(f"{rel}: 双链目标不存在 [[{target}]]")
    for k, v in ids.items():
        if len(v) > 1:
            errors.append(f"知识 ID 重复 {k}: {v}（R2.5）")
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"检查 {len(cards)} 篇：ERROR {len(errors)}，WARN {len(warnings)}")
    return 1 if errors else 0


# --------------------------------------------------------------------------- build
META_ORDER = ("id", "title", "models", "firmware", "audience", "severity", "status", "evidence_level", "updated")


def render_release(card: tuple, scope: str) -> str | None:
    """scope=对外：仅含终端用户/B端客户层，剔除 FAE 与来源小节；scope=内部：全文。"""
    f, fm, body, secs = card
    rel = f.relative_to(KB_DIR).as_posix()
    status = fm.get("status")
    level = str(fm.get("evidence_level") or "").upper()
    if status == "冲突待裁决" or level == "D":
        return None
    aud = fm.get("audience") or []
    is_meta = rel.startswith("00-总览")
    if scope == "对外":
        if is_meta and "术语与型号速查" not in rel:
            return None
        if not ({"终端用户", "B端客户"} & set(aud)):
            return None
    else:
        if is_meta and not any(k in rel for k in ("术语与型号速查", "排障通用流程")):
            return None
    rows = [(k, fm.get(k)) for k in META_ORDER if fm.get(k) not in (None, "", [])]
    table = ["| 字段 | 值 |", "|---|---|"] + [
        f"| {k} | {'、'.join(v) if isinstance(v, list) else v} |" for k, v in rows]
    chunks = [f"# {fm.get('title', f.stem)}", "", "## 知识信息", "", *table, ""]
    for head, text in secs.items():
        if scope == "对外" and (head.startswith("FAE") or head.startswith("来源与证据")):
            continue
        text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
        chunks += [f"## {head}", text.strip(), ""]
    return "\n".join(chunks).rstrip() + "\n"


def cmd_build(args) -> int:
    if not RELEASE_DIR.exists():
        pass
    stats = {"对外": 0, "内部": 0}
    skipped = []
    for scope in ("对外", "内部"):
        out = RELEASE_DIR / scope
        if out.exists():
            for p in out.glob("*.md"):
                p.unlink()
        out.mkdir(parents=True, exist_ok=True)
        for card in load_cards():
            if not card[1].get("id"):
                continue
            text = render_release(card, scope)
            if text is None:
                if scope == "内部" and card[1].get("status") in ("冲突待裁决",) or (scope == "内部" and str(card[1].get("evidence_level", "")).upper() == "D"):
                    skipped.append(f"{card[1].get('id')}（{card[1].get('status')}/{card[1].get('evidence_level')}）")
                continue
            name = f"{card[1]['id']}_{safe_name(card[1].get('title') or card[0].stem, 60)}.md"
            (out / name).write_text(text, encoding="utf-8", newline="\n")
            stats[scope] += 1
    dump_json(RELEASE_DIR / "_build_manifest.json", {
        "built_at": time.strftime("%Y-%m-%d %H:%M:%S"), "counts": stats, "excluded": sorted(set(skipped)),
        "note": "对外=终端用户+B端客户层；内部=全文。D 级与冲突待裁决不发布。",
    })
    print(f"发布包已生成：对外 {stats['对外']} 篇，内部 {stats['内部']} 篇 -> {RELEASE_DIR}")
    if skipped:
        print(f"未发布（D 级 / 冲突待裁决）：{len(set(skipped))} 篇")
    return 0


# --------------------------------------------------------------------------- push
def cmd_push(b: Bailian, args) -> int:
    if args.scope not in ("对外", "内部"):
        print("scope 只能是 对外 或 内部")
        return 1
    src = RELEASE_DIR / args.scope
    if not src.exists():
        print(f"发布包不存在，请先执行 build：{src}")
        return 1
    files = sorted(src.glob("*.md"))
    name = args.index_name or f"FAE问题处理知识库-{args.scope}-v1"
    print("待执行的云端写操作（R6.2）：")
    print(f"  - scope：{args.scope}\n  - 索引名：{name}\n  - 文件数：{len(files)}")
    if not args.execute:
        print("dry-run：未上传、未创建索引（加 --execute 才会执行）。")
        return 0
    cats = b.list_categories()
    if not cats:
        print("数据中心没有可用类目")
        return 1
    cat = next((c for c in cats if c.get("isDefault")), cats[0])
    existing = b.list_files(cat["categoryId"])
    by_name = {f.get("fileName"): f for f in existing}
    doc_ids, reused, uploaded = [], 0, 0
    for p in files:
        content = p.read_bytes()
        remote = by_name.get(p.name)
        if remote and int(remote.get("sizeBytes") or 0) == len(content):
            fid, reused = remote["fileId"], reused + 1
        else:
            fid, uploaded = b.upload_file(cat["categoryId"], p.name, content), uploaded + 1
            time.sleep(0.2)
        doc_ids.append(fid)
        print(f"  {p.name} -> {fid}")
    data = b.create_index(name, f"FAE 问题处理知识库（{args.scope}），由本地知识库自动发布", doc_ids)
    log = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "scope": args.scope, "index_name": name,
           "index_id": data.get("pipelineId"), "ingestion_id": data.get("ingestionId"),
           "files": len(files), "uploaded": uploaded, "reused": reused, "category_id": cat["categoryId"]}
    hist = []
    if (RELEASE_DIR / "_release_log.json").exists():
        hist = json.loads((RELEASE_DIR / "_release_log.json").read_text(encoding="utf-8"))
    hist.append(log)
    dump_json(RELEASE_DIR / "_release_log.json", hist)
    print(f"已创建索引 {log['index_id']}，导入任务 {log['ingestion_id']}，上传 {uploaded}，复用 {reused}")
    return 0


def cmd_smoke(b: Bailian, args) -> int:
    queries = ["摄像头配网失败怎么办", "设备显示离线怎么排查", "电池摄像机耗电特别快", "按复位键没有反应",
               "摄像机有 IP 但是不出图像", "收不到报警推送", "4G 摄像机插入 SIM 卡无法上网"]
    results = []
    for q in queries:
        nodes = b.retrieve(args.index_id, q, 3)
        results.append({"query": q, "hits": [{"doc": (n.get("metadata") or {}).get("doc_name"), "score": n.get("score")} for n in nodes]})
        print(f"Q：{q}")
        for n in nodes:
            md = n.get("metadata") or {}
            print(f"   - {float(n.get('score') or 0):.3f}  {md.get('doc_name')}")
    dump_json(RELEASE_DIR / "_smoke.json", {"index_id": args.index_id, "time": time.strftime("%Y-%m-%d %H:%M:%S"), "results": results})
    return 0


# --------------------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("list"); p.add_argument("--json", action="store_true")
    p = sub.add_parser("pull"); p.add_argument("--out", type=Path)
    p = sub.add_parser("retrieve"); p.add_argument("index_id"); p.add_argument("query"); p.add_argument("--top-k", type=int, default=5)
    sub.add_parser("check")
    sub.add_parser("build")
    p = sub.add_parser("push"); p.add_argument("--scope", required=True, choices=["对外", "内部"]); p.add_argument("--index-name")
    p.add_argument("--execute", action="store_true", help="默认 dry-run；带此参数才真正上传并创建索引")
    p = sub.add_parser("smoke"); p.add_argument("index_id")
    args = ap.parse_args()
    if args.cmd == "check":
        return cmd_check(args)
    if args.cmd == "build":
        return cmd_build(args)
    try:
        b = Bailian(load_config())
        return {"list": cmd_list, "pull": cmd_pull, "retrieve": cmd_retrieve,
                "push": cmd_push, "smoke": cmd_smoke}[args.cmd](b, args) or 0
    except (ConfigError, RuntimeError) as e:
        print(f"失败：{e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
