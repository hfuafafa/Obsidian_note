#!/usr/bin/env bash
# 批量处理 vault 内所有超过 90 MiB 的附件：
# 已在 Release 的跳过，没传过的自动上传，并尽量把下载链接补进引用它的笔记。
#
# 用法（Git Bash）：
#   ./scripts/sync-large-assets.sh
#
# 想改成真正全自动，可用 Windows 计划任务定时调用本脚本。

set -euo pipefail

RAW_VAULT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VAULT="$RAW_VAULT"
if command -v cygpath >/dev/null 2>&1; then
    VAULT="$(cygpath -m "$RAW_VAULT")"
fi
cd "$VAULT"

REPO="hfuafafa/Obsidian_note"
TAG="${RELEASE_TAG:-vault-assets-20261130}"
UPLOADER="$VAULT/scripts/upload-large-asset.sh"
EXCLUDE="$VAULT/.git/info/exclude"

TOKEN=$(printf 'protocol=https\nhost=github.com\n\n' | git credential fill | sed -n 's/^password=//p')
[ -n "$TOKEN" ] || { echo "取不到 GitHub 凭据，请先确认能正常 push 到 GitHub。" >&2; exit 1; }

API="https://api.github.com/repos/$REPO"
# 先拿 Release ID，再查它的 assets；/releases/tags/<tag>/assets 不是有效端点，
# 直接查会返回空清单，导致把已备份的文件误判成未上传而重复上传。
REL_ID=$(curl -sS -m 30 -H "Authorization: Bearer $TOKEN" \
    "$API/releases/tags/$TAG" \
    | python -c "import sys,json; print(json.load(sys.stdin).get('id',''))")
ASSETS=""
if [ -n "$REL_ID" ]; then
    ASSETS=$(curl -sS -m 30 -H "Authorization: Bearer $TOKEN" \
        "$API/releases/$REL_ID/assets" \
        | python -c "import sys,json
d=json.load(sys.stdin)
print('\n'.join(a['name'] for a in d) if isinstance(d,list) else '')")
fi

echo "Release $TAG 现有资产：${ASSETS:-（空）}"
echo "扫描 vault 中超过 90 MiB 的文件…"
echo

UPLOADED=0
SKIPPED=0
FAILED=0

while IFS= read -r -d '' f; do
    REL="${f#"$VAULT"/}"
    NAME="$(basename "$f")"

    # 双保险：确保这个大文件永远不会被 Git 提交
    if ! grep -qxF "$REL" "$EXCLUDE" 2>/dev/null; then
        echo "$REL" >> "$EXCLUDE"
    fi

    # 找到引用这个附件的笔记（通常是 ![[文件名]] 短链）
    NOTE="$(grep -rlF --include='*.md' --exclude-dir=.git --exclude-dir=.obsidian \
        "![[$NAME]]" "$VAULT" 2>/dev/null | head -1 || true)"
    NOTE="${NOTE//\\//}"
    if [ -n "$NOTE" ] && grep -qF 'releases/download' "$NOTE" 2>/dev/null; then
        NOTE=""   # 笔记里已经有下载链接了，避免重复追加
    fi

    if printf '%s\n' "$ASSETS" | grep -qxF "$NAME"; then
        echo "[已在云端] $REL"
        SKIPPED=$((SKIPPED + 1))
        continue
    fi

    echo "[待上传]   $REL"
    if "$UPLOADER" "$REL" ${NOTE:+"$NOTE"}; then
        UPLOADED=$((UPLOADED + 1))
    else
        echo "  上传失败，下次运行会重试: $REL" >&2
        FAILED=$((FAILED + 1))
    fi
    echo
done < <(find "$VAULT" -type f -size +90M \
    -not -path '*/.git/*' -not -path '*/.obsidian/*' \
    -not -path '*/node_modules/*' -print0)

echo "=========================================="
echo "新上传 $UPLOADED 个，已在云端 $SKIPPED 个，失败 $FAILED 个"
if [ "$FAILED" -gt 0 ]; then
    echo "失败的文件保留在本机且已被 exclude 隔离，重跑本脚本即可续传。"
    exit 1
fi
