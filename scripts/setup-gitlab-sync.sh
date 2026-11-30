#!/usr/bin/env bash
# 一次性配置：把本机 Obsidian 仓库同时推送到 GitHub 和内网 GitLab。
# 只需提供一个 GitLab Personal Access Token，其余全部自动完成。
#
# 用法（Git Bash，二选一）：
#   ./scripts/setup-gitlab-sync.sh <PAT>
#   ./scripts/setup-gitlab-sync.sh          # 不带参数则交互式输入，token 不进命令历史
#   ./scripts/setup-gitlab-sync.sh <PAT> <用户名>   # 用户名默认 jianlin
#
# PAT 生成页面（Edge 已登录，勾 write_repository，创建后立刻复制）：
#   http://192.168.1.70:18080/-/user_settings/personal_access_tokens
#   或 http://192.168.1.70:18080/profile/personal_access_tokens

set -euo pipefail

RAW_VAULT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VAULT="$RAW_VAULT"
if command -v cygpath >/dev/null 2>&1; then
    VAULT="$(cygpath -m "$RAW_VAULT")"
fi
cd "$VAULT"

USERNAME="${2:-jianlin}"
TOKEN="${1:-}"
if [ -z "$TOKEN" ]; then
    printf 'GitLab Personal Access Token: '
    read -r -s TOKEN
    printf '\n'
fi
if [ -z "$TOKEN" ]; then
    echo "没有拿到 token，已退出。" >&2
    exit 1
fi

GITLAB_URL="$(git remote get-url gitlab)"
GITHUB_URL="$(git remote get-url origin)"

echo "GitHub: $GITHUB_URL"
echo "GitLab: $GITLAB_URL"
echo "用户  : $USERNAME"

# 1. 凭据只存进 Windows 凭据管理器，不写进 .git/config 或任何文件
echo "=== 1/5 保存凭据 ==="
for H in "192.168.1.70:18080" "192.168.1.70"; do
    printf 'protocol=http\nhost=%s\nusername=%s\npassword=%s\n\n' "$H" "$USERNAME" "$TOKEN" | git credential approve
done
TOKEN=""
echo "已存入凭据管理器（两种 host 写法都存，避免端口匹配差异）"

# 2. 验证认证
echo "=== 2/5 验证 GitLab 认证 ==="
if ! git ls-remote gitlab >/dev/null 2>&1; then
    echo "认证失败：token 无效、权限不足，或 GitLab 不可达。" >&2
    echo "请确认 PAT 勾选了 write_repository，然后重新运行本脚本。" >&2
    exit 1
fi
echo "认证成功"

# 3. 检查 GitLab 仓库是否已有内容，绝不覆盖别人的提交
echo "=== 3/5 检查 GitLab 仓库状态 ==="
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

# 4. origin 配双 pushurl：GitHub 必须在前，这样内网不可达时 GitHub 已经推成功
echo "=== 4/5 配置双远端推送 ==="
git config --local --unset-all remote.origin.pushurl 2>/dev/null || true
git remote set-url --add --push origin "$GITHUB_URL"
git remote set-url --add --push origin "$GITLAB_URL"
echo "推送目标："
git remote get-url --push --all origin | sed 's/^/  /'

# 5. 首次推送并核对三端
echo "=== 5/5 首次推送 ==="
if ! git push origin main; then
    echo "push 未全部成功。可能是不在公司内网导致 GitLab 不可达。" >&2
    echo "GitHub 通常已经推送成功，下面会分别核对。" >&2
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
    echo "三端尚未一致，请把上面的输出发我排查。"
fi
