#!/usr/bin/env bash
# 把超过 GitHub 单文件 100 MB 限制的附件上传到私有仓库的 Release，
# 并把下载链接写进笔记。Git 仓库本身永远不保存这个文件。
#
# 用法（Git Bash）：
#   ./scripts/upload-large-asset.sh "11.30/attachments/大文件.zip"
#   ./scripts/upload-large-asset.sh "11.30/attachments/大文件.zip" "11.30/笔记.md"
#
# 说明：
#   - 凭据从 Windows 凭据管理器读取（git credential fill），脚本内不保存任何 token。
#   - 会自动把该文件写入 .git/info/exclude，确保它不会被自动同步提交进 Git 历史。
#   - Release 里已有同名资产时会先删除旧的，因此可以重复上传更新版本。
#   - 想换一个 Release，用 RELEASE_TAG=xxx ./scripts/upload-large-asset.sh ...

set -euo pipefail

RAW_VAULT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# 统一成 C:/... 形式：Git Bash 的 pwd 返回 /c/...，而用户常传 C:\...，
# 两种写法混用会让「文件是否在 vault 内」的判断失效，原生 curl 也会找不到文件。
VAULT="$RAW_VAULT"
if command -v cygpath >/dev/null 2>&1; then
    VAULT="$(cygpath -m "$RAW_VAULT")"
fi
REPO="hfuafafa/Obsidian_note"
TAG="${RELEASE_TAG:-vault-assets-20261130}"
MIN=$((90 * 1024 * 1024))        # 与 .obsidian/hooks/pre-commit 的阈值一致
MAX=$((2 * 1024 * 1024 * 1024))  # GitHub Release 单文件上限 2 GiB

usage() {
    cat <<'EOF'
用法: upload-large-asset.sh <大文件路径> [要写入链接的笔记路径]

  大文件路径   相对于 vault 根目录，或绝对路径。
  笔记路径     可选；给了就把下载链接自动追加到笔记末尾。

小于 90 MiB 的文件不需要走这里，放进笔记文件夹的 attachments/ 子目录即可，
obsidian-git 会在 3 分钟内自动同步。
EOF
}

[ $# -ge 1 ] || { usage; exit 1; }
case "${1:-}" in -h|--help) usage; exit 0 ;; esac

FILE="${1//\\//}"
NOTE="${2:-}"
NOTE="${NOTE//\\//}"

# 相对路径按 vault 根目录解析，再统一成与 VAULT 相同的形式
case "$FILE" in /* | [A-Za-z]:*) ;; *) FILE="$VAULT/$FILE" ;; esac
if command -v cygpath >/dev/null 2>&1; then
    FILE="$(cygpath -m "$FILE")"
fi
[ -f "$FILE" ] || { echo "找不到文件: $FILE" >&2; exit 1; }

SIZE=$(wc -c < "$FILE")
echo "文件: $FILE"
echo "大小: $SIZE 字节"

if [ "$SIZE" -lt "$MIN" ]; then
    echo "小于 90 MiB，不需要传 Release。直接放进笔记所在文件夹的 attachments/ 子目录即可，自动同步会处理。"
    exit 0
fi
if [ "$SIZE" -gt "$MAX" ]; then
    echo "超过 Release 单文件 2 GiB 上限，请改用 Git LFS / 内网 GitLab / 网盘。" >&2
    exit 1
fi

REL="${FILE#"$VAULT"/}"
if [ "$REL" = "$FILE" ]; then
    echo "文件不在 vault 内，请先把附件放进某个笔记文件夹的 attachments/ 子目录。" >&2
    exit 1
fi

cd "$VAULT"

TOKEN=$(printf 'protocol=https\nhost=github.com\n\n' | git credential fill | sed -n 's/^password=//p')
[ -n "$TOKEN" ] || { echo "取不到 GitHub 凭据，请先确认 Git 能正常 push 到 GitHub。" >&2; exit 1; }

API="https://api.github.com/repos/$REPO"
gh_api() {
    curl -sS -m 30 \
        -H "Authorization: Bearer $TOKEN" \
        -H "Accept: application/vnd.github+json" \
        "$@"
}

# 1. 找到（或创建）用于存放大附件的 Release
REL_ID=$(gh_api "$API/releases/tags/$TAG" | python -c "import sys,json; print(json.load(sys.stdin).get('id',''))")
if [ -z "$REL_ID" ]; then
    echo "Release $TAG 不存在，正在创建…"
    REL_ID=$(gh_api -X POST "$API/releases" \
        -d "{\"tag_name\":\"$TAG\",\"name\":\"笔记大附件\",\"body\":\"Obsidian 笔记中超过 GitHub 单文件 100 MB 限制的附件存放处。\"}" \
        | python -c "import sys,json; print(json.load(sys.stdin)['id'])")
fi
echo "Release: $TAG (ID $REL_ID)"

NAME="$(basename "$FILE")"
ENC=$(python -c "import sys,urllib.parse; print(urllib.parse.quote(sys.argv[1], safe=''))" "$NAME")

# 2. 同名资产：大小一致就复用，避免「先删后传」之间上传失败造成云端空窗
ASSET_JSON="$(gh_api "$API/releases/$REL_ID/assets")"
MATCH="$(printf '%s' "$ASSET_JSON" | python -c "
import sys, json
name = sys.argv[1]
a = next((x for x in json.load(sys.stdin) if x['name'] == name), None)
print('%s %s %s' % (a['id'], a['size'], a['browser_download_url']) if a else '')
" "$NAME")"
OLD_ID=""; OLD_SIZE=""; OLD_URL=""
if [ -n "$MATCH" ]; then
    OLD_ID="$(printf '%s' "$MATCH" | cut -d' ' -f1)"
    OLD_SIZE="$(printf '%s' "$MATCH" | cut -d' ' -f2)"
    OLD_URL="$(printf '%s' "$MATCH" | cut -d' ' -f3)"
fi

RESULT=""
if [ -n "$OLD_ID" ] && [ "$OLD_SIZE" = "$SIZE" ] && [ "${FORCE:-0}" != "1" ]; then
    echo "同名资产已存在且大小一致（${SIZE} 字节），直接复用，不重复上传。"
    URL="$OLD_URL"
else
    if [ -n "$OLD_ID" ]; then
        echo "发现同名旧资产，先删除再上传（想强制刷新可用 FORCE=1）…"
        gh_api -X DELETE "$API/releases/assets/$OLD_ID" > /dev/null
    fi
    # 3. 上传（100 MB 级别可能需要几分钟）
    echo "上传中…"
    RESULT="$(curl -sS -m 1800 -X POST \
        -H "Authorization: Bearer $TOKEN" \
        -H "Accept: application/vnd.github+json" \
        -H "Content-Type: application/octet-stream" \
        --data-binary @"$FILE" \
        "https://uploads.github.com/repos/$REPO/releases/$REL_ID/assets?name=$ENC")"
    URL="$(printf '%s' "$RESULT" | python -c "import sys,json; print(json.load(sys.stdin).get('browser_download_url',''))")"
fi
if [ -z "$URL" ]; then
    echo "上传失败: $(printf '%s' "$RESULT" | head -c 400)" >&2
    exit 1
fi

# 4. 双保险：确保这个文件永远不会被 Git 提交
EXCLUDE="$VAULT/.git/info/exclude"
if ! grep -qxF "$REL" "$EXCLUDE" 2>/dev/null; then
    echo "$REL" >> "$EXCLUDE"
fi
git reset -q HEAD -- "$REL" 2>/dev/null || true

# 5. 生成可粘进笔记的 Markdown
MB=$(python -c "print(round($SIZE/1024/1024, 1))")
SNIPPET="> 此附件 ${MB} MB，超过 GitHub 单文件 100 MB 上限，不进 Git 仓库。
> 云端备份：[${NAME}](${URL})（私有仓库，需登录 GitHub）；本地副本在 \`$(dirname "$REL")/\`。"

echo
echo "上传成功：$URL"
echo
echo "把下面这段粘进笔记（或下次把笔记路径作为第 2 个参数）："
echo "------------------------------------------------------------"
echo "$SNIPPET"
echo "------------------------------------------------------------"

if [ -n "$NOTE" ]; then
    case "$NOTE" in /* | [A-Za-z]:*) ;; *) NOTE="$VAULT/$NOTE" ;; esac
    if command -v cygpath >/dev/null 2>&1; then
        NOTE="$(cygpath -m "$NOTE")"
    fi
    [ -f "$NOTE" ] || { echo "笔记不存在: $NOTE" >&2; exit 1; }
    printf '\n%s\n' "$SNIPPET" >> "$NOTE"
    echo "已追加到: $NOTE （obsidian-git 会在 3 分钟内自动同步这段改动）"
fi
