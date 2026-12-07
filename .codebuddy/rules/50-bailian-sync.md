---
description: R5 百炼同步与发布——pull 镜像、build 发布包、check 门禁、push 新索引的硬约束；禁止改动或删除线上旧库。执行任何百炼读写前必读。
alwaysApply: true
---

# R5 · 百炼同步与发布

## R5.1 现状基线（2026-12-07 实测）

| 项 | 值 |
|----|----|
| 业务空间 | `llm-ge3uxfziq1q4jjqb`（域名 `llm-ge3uxfziq1q4jjqb.cn-beijing.maas.aliyuncs.com`） |
| 线上旧索引 | `flpbhn6uqk`，名称 `knowledge base`，描述 `Customer Service knowledge base` |
| 旧库内容 | 1 份英文文档《Camera_FAQ_Knowledge_Base.md》（89,501 字节，250 个切片，2026-07-10 上传） |
| 数据中心 | 类目「默认类目」`cate_a58349ed741942958b8f455100c86748_10049644`；同名文件重复上传 3 份，仅 1 份入索引 |
| 切片配置 | `chunkSize=1000 / overlap=100`，向量 `text-embedding-v4`，重排 `qwen3-rerank` |

## R5.2 命令（MUST 使用脚本，禁止手写 curl）

| 命令 | 作用 | 云端副作用 |
|------|------|-----------|
| `python scripts/bailian_sync.py list` | 列出索引 | 无 |
| `python scripts/bailian_sync.py pull` | 镜像索引/文档/切片到 `百炼原库镜像/` | 无 |
| `python scripts/bailian_sync.py check` | 发布前门禁（frontmatter / 禁用词 / 证据链 / 双链 / 受众越界） | 无 |
| `python scripts/bailian_sync.py build` | 生成 `发布包/`（对外 + 内部两套 md） | 无 |
| `python scripts/bailian_sync.py push --scope 对外\|内部` | **默认 dry-run**，只打印将上传的文件数与索引名 | 无 |
| `python scripts/bailian_sync.py push --scope 对外\|内部 --execute` | 真正上传发布包到数据中心并**新建**索引 | **有**，需 Gate S3 批准 |
| `python scripts/bailian_sync.py smoke <index_id>` | 对新索引做 7 条典型问题检索冒烟，写 `_smoke.json` | 无 |

## R5.3 硬约束

| 编号 | 规则 | 禁止 |
|------|------|------|
| R5.1 | 百炼没有「下载原文件」的公开接口，`pull` 以**切片回拼**作为镜像方式；镜像文件头必须注明「非原始文件」 | ❌ 禁止把回拼文本冒充原始文档 |
| R5.2 | `pull` 必须幂等：重复执行覆盖同名产物，不产生副本；失败文档写入 `_failed.json` 并以非零退出提示 | ❌ 禁止静默吞掉失败 |
| R5.3 | 线上旧索引 `flpbhn6uqk` 及其文档**只读**；新旧并行期间不得删除、不得向其追加文件 | ❌ 禁止调用 delete index / delete document / delete file |
| R5.4 | 新索引必须用新名称（`FAE问题处理知识库-<对外\|内部>-v<主版本>`，≤20 字符），通过 `create_v2` + `DATA_CENTER_FILE` + 显式 `docIds` 创建 | ❌ 禁止 `sourceType` 缺省提交（会导入整个数据中心） |
| R5.5 | `push` 之前必须 `check` 通过（退出码 0），且 `push` 只上传 `发布包/` 中 `status != 冲突待裁决` 且 `evidence_level != D` 的文档 | ❌ 禁止把 D 级经验推测或未裁决冲突发布到云端 |
| R5.6 | 上传文件按内容 MD5 去重：数据中心已有同 MD5 文件时复用其 `fileId`，不得重复上传 | ❌ 禁止制造同名重复文件（旧库已出现 3 份重复） |
| R5.7 | 发布包拆分：`发布包/对外/`（终端用户 + B 端客户层，**不含任何 FAE 小节**）与 `发布包/内部/`（全文）；两套分别建索引 | ❌ 禁止把 FAE 调试命令、内网路径、设备 ID 混入对外索引 |
| R5.8 | frontmatter 在发布包中渲染为正文首部的「知识信息」表（型号/固件/受众/状态/更新日期），不保留 YAML 原文 | ❌ 禁止 YAML 原样入库污染切片 |
| R5.9 | 每次云端写操作必须把 `indexId / ingestionId / 文件数 / 时间` 记录到 `发布包/_release_log.json` | ❌ 禁止无记录发布 |
| R5.10 | 新索引发布后必须用 `retrieve` 做冒烟（≥5 条典型问题），结果存 `发布包/_smoke.json` | ❌ 禁止未冒烟即宣布发布完成 |
