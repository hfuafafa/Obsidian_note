#!/usr/bin/env bash
# 一次性配置：把本机 Obsidian 仓库同时推送到 GitHub 和内网 GitLab。
#
# 用法（Git Bash）：
#   ./scripts/setup-gitlab-sync.sh                 # 凭据已存则免输入，否则交互式输入
#   ./scripts/setup-gitlab-sync.sh <PAT> [用户名]  # 用户名默认 jianlin
#   ./scripts/setup-gitlab-sync.sh --status       # 查看当前三端状态
#   ./scripts/setup-gitlab-sync.sh --disable      # 临时摘掉 GitLab 自动推送（离开内网时用）
#
# PAT 生成页面（Edge 已登录，勾 api + write_repository，创建后立刻复制）：
#   http://192.168.1.70:18080/-/user_settings/personal_access_tokens
#   或 http://192.168.1.70:18080/profile/personal_access_tokens

set -euo pipefail

RAW_VAULT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VAULT="$RAW_VAULT"
if command -v cygpath >/dev/null 2>&1; then
    VAULT="$(cygpath -m "$RAW_VAULT")"
fi
cd "$VAULT"

case "${1:-}" in
    --status)
        echo "推送目标："
        git remote get-url --push --all origin | sed 's/^/  /'
        echo "本地            : $(git rev-parse HEAD)"
        echo "GitHub main     : $(git ls-remote origin refs/heads/main 2>/dev/null | cut -f1)"
        echo "GitLab main     : $(git ls-remote gitlab refs/heads/main 2>/dev/null | cut -f1)"
        echo "GitLab 镜像分支 : $(git ls-remote gitlab refs/heads/obsidian-sync 2>/dev/null | cut -f1)"
        exit 0
        ;;
    --disable)
        git config --local --unset-all remote.origin.pushurl 2>/dev/null || true
        echo "已摘掉 GitLab 自动推送，恢复为只推 GitHub。"
        echo "gitlab remote 与凭据都保留，权限到位后直接重跑本脚本即可。"
        exit 0
        ;;
esac

USERNAME="${2:-jianlin}"
TOKEN="${1:-}"
STORE_CREDS=1

# 凭据管理器里已有可用凭据时，不必再输一次 token
if [ -z "$TOKEN" ] && git ls-remote gitlab >/dev/null 2>&1; then
    echo "检测到凭据管理器里已有可用的 GitLab 凭据，跳过 token 输入。"
    STORE_CREDS=0
elif [ -z "$TOKEN" ]; then
    printf 'GitLab Personal Access Token: '
    read -r -s TOKEN
    printf '\n'
fi
if [ "$STORE_CREDS" = 1 ] && [ -z "$TOKEN" ]; then
    echo "没有拿到 token，已退出。" >&2
    exit 1
fi

GITLAB_URL="$(git remote get-url gitlab)"
GITHUB_URL="$(git remote get-url origin)"

echo "GitHub: $GITHUB_URL"
echo "GitLab: $GITLAB_URL"
echo "用户  : $USERNAME"

# 1. 凭据只存进 Windows 凭据管理器，不写进 .git/config 或任何文件
echo "=== 1/6 保存凭据 ==="
if [ "$STORE_CREDS" = 1 ]; then
    for H in "192.168.1.70:18080" "192.168.1.70"; do
        printf 'protocol=http\nhost=%s\nusername=%s\npassword=%s\n\n' "$H" "$USERNAME" "$TOKEN" | git credential approve
    done
    TOKEN=""
    echo "已存入凭据管理器（两种 host 写法都存，避免端口匹配差异）"
else
    echo "沿用已存储的凭据"
fi

# 2. 验证认证
echo "=== 2/6 验证 GitLab 认证 ==="
if ! git ls-remote gitlab >/dev/null 2>&1; then
    echo "认证失败：token 无效、权限不足，或 GitLab 不可达。" >&2
    echo "请确认 PAT 勾选了 write_repository，然后重新运行本脚本。" >&2
    exit 1
fi
echo "认证成功"

# 3. 推送权限预检：能读不代表能写，Guest + 受保护 main 会在 push 时 403
echo "=== 3/6 检查推送权限 ==="
API="http://192.168.1.70:18080/api/v4"
PROJ="software_pm%2Ffae_kb"
TOK_FOR_API="$(printf 'protocol=http\nhost=192.168.1.70:18080\n\n' | git credential fill | sed -n 's/^password=//p')"

LEVEL="$(curl -sS --noproxy '*' -m 20 -H "PRIVATE-TOKEN: $TOK_FOR_API" "$API/projects/$PROJ" \
    | python -c "
import sys, json
try:
    d = json.load(sys.stdin)
    p = d.get('permissions') or {}
    a = [x.get('access_level', 0) for x in (p.get('project_access'), p.get('group_access')) if x]
    print(max(a) if a else 0)
except Exception:
    print(0)
" 2>/dev/null || echo 0)"

NEED="$(curl -sS --noproxy '*' -m 20 -H "PRIVATE-TOKEN: $TOK_FOR_API" "$API/projects/$PROJ/protected_branches" \
    | python -c "
import sys, json
need = 40
try:
    d = json.load(sys.stdin)
    for b in (d if isinstance(d, list) else []):
        if b.get('name') == 'main':
            lv = [x.get('access_level', 0) for x in b.get('push_access_levels', [])]
            need = max(lv) if lv else 40
except Exception:
    pass
print(need)
" 2>/dev/null || echo 40)"
TOK_FOR_API=""

echo "账号权限等级: ${LEVEL:-0}  (10=Guest 20=Reporter 30=Developer 40=Maintainer 50=Owner)"
echo "main 分支要求: ${NEED:-40}"
if [ "${LEVEL:-0}" -eq 0 ]; then
    echo "无法读取项目权限，请确认 PAT 含 api 或 read_api scope。" >&2
    echo "为避免配置后持续 403，本次不挂 GitLab 自动推送。" >&2
    exit 1
fi
if [ "${LEVEL:-0}" -lt "${NEED:-40}" ]; then
    echo
    echo "main 分支受保护（要求 ${NEED:-40}），当前角色 ${LEVEL:-0} 无法直接推 main。" >&2
    echo "token 本身没问题，这是项目角色 / 分支保护设置。" >&2
    if [ "${LEVEL:-0}" -ge 30 ]; then
        echo "Developer 及以上可以推非保护分支：pre-push 钩子已把 main 自动镜像到" >&2
        echo "GitLab 的 obsidian-sync 分支，内容其实已经在 GitLab 上了。" >&2
        echo "想改成 main-to-main 真双同步，请让管理员二选一：" >&2
        echo "  1) 把 ${USERNAME} 提升为 Maintainer(40)" >&2
        echo "  2) Settings → Repository → Protected branches 把 main 的 Allowed to push 放宽到 Developers" >&2
    else
        echo "当前角色低于 Developer，连非保护分支也推不了。" >&2
        echo "请让管理员在 GitLab → Manage → Members 把 ${USERNAME} 至少提升为 Developer(30)，" >&2
        echo "或直接提升为 Maintainer(40)。" >&2
    fi
    echo "为避免 obsidian-git 每 3 分钟报 403，本次不会把 GitLab 挂到自动推送上。" >&2
    exit 1
fi
echo "推送权限足够"

# 4. 检查 GitLab 仓库是否已有内容，绝不覆盖别人的提交
echo "=== 4/6 检查 GitLab 仓库状态 ==="
REFS="$(git ls-remote --heads gitlab || true)"
if [ -z "$REFS" ]; then
    echo "空仓库，可以放心首次推送"
else
    echo "GitLab 已有分支："
    printf '%s\n' "$REFS" | sed 's/^/  /'
    if printf '%s\n' "$REFS" | grep -q 'refs/heads/main'; then
        if git fetch -q gitlab main 2>/dev/null && git merge-base --is-ancestor FETCH_HEAD HEAD 2>/dev/null; then
            echo "GitLab 历史是本地的子集，可以安全快进"
        else
            echo "GitLab 上存在本地没有的提交，已停止，避免覆盖。" >&2
            echo "请先人工协调两边历史，或明确指定处理方式后再运行。" >&2
            exit 1
        fi
    else
        echo "GitLab 没有 main 分支，本次推送会新建 main"
    fi
fi

# 5. origin 配双 pushurl：GitHub 必须在前，这样内网不可达时 GitHub 已经推成功
echo "=== 5/6 配置双远端推送 ==="
git config --local --unset-all remote.origin.pushurl 2>/dev/null || true
git remote set-url --add --push origin "$GITHUB_URL"
git remote set-url --add --push origin "$GITLAB_URL"
echo "推送目标："
git remote get-url --push --all origin | sed 's/^/  /'

# 6. 首次推送并核对三端
echo "=== 6/6 首次推送 ==="
if ! git push origin main; then
    echo "push 未全部成功，下面分别核对。" >&2
fi

LOCAL="$(git rev-parse HEAD)"
GH="$(git ls-remote origin refs/heads/main | cut -f1)"
GL="$(git ls-remote gitlab refs/heads/main | cut -f1)"
echo
echo "本地  : $LOCAL"
echo "GitHub: $GH"
echo "GitLab: $GL"
if [ "$GH" = "$LOCAL" ] && [ "$GL" = "$LOCAL" ]; then
    echo "三端一致，双同步已生效。obsidian-git 之后每次自动同步都会推到两边。"
else
    echo "三端尚未一致。若 GitLab 报 403，可先跑 --disable 恢复单链路，再排查权限。"
fi
