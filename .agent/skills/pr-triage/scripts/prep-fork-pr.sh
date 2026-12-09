#!/usr/bin/env bash
# 准备 PR 的本地修复分支；不推送、不合并远端、不覆盖已有分支。
# 退出码：0 成功；1 环境/状态错误；2 fork 不允许维护者修改；3 merge 冲突。
set -euo pipefail
REPO=""
PR=""
MODE=run
while [ $# -gt 0 ]; do
  case "$1" in
    --repo)
      [ $# -ge 2 ] && [[ "$2" != --* ]] || { echo '错误: --repo 缺少值' >&2; exit 1; }
      REPO="$2"; shift 2 ;;
    --status|--abort) MODE=${1#--}; shift ;;
    -h|--help)
      echo 'prep-fork-pr.sh N [--repo owner/name] [--status|--abort]'; exit 0 ;;
    ''|*[!0-9]*) echo "错误:无效参数 $1" >&2; exit 1 ;;
    *) [ -z "$PR" ] || { echo '错误:只能指定一个 PR' >&2; exit 1; }; PR="$1"; shift ;;
  esac
done
[[ "$PR" =~ ^[1-9][0-9]*$ ]] || { echo '错误:必须提供正整数 PR 编号' >&2; exit 1; }
WORK="pr-prep/$PR"
if [ "$MODE" = abort ]; then
  [ "$(git branch --show-current)" = "$WORK" ] || { echo "错误:当前不是 ${WORK}，不中止其他分支的 merge" >&2; exit 1; }
  git rev-parse -q --verify MERGE_HEAD >/dev/null || { echo '错误:没有进行中的 merge' >&2; exit 1; }
  git merge --abort
  echo "已中止 merge；保留 $WORK 和当前分支。"
  exit 0
fi
for tool in gh python3 git; do
  command -v "${tool}" >/dev/null || { echo "错误:未找到 ${tool}" >&2; exit 1; }
done
gh auth status >/dev/null 2>&1 || { echo '错误:gh 未认证' >&2; exit 1; }
if [ -z "$REPO" ]; then
  REPO=$(gh repo view --json nameWithOwner --jq .nameWithOwner)
fi
[[ "$REPO" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] || { echo '错误:无效仓库名' >&2; exit 1; }
INFO=$(gh pr view "$PR" --repo "$REPO" --json number,title,state,headRefName,headRefOid,baseRefName,isCrossRepository,maintainerCanModify,mergeable,mergeStateStatus,headRepositoryOwner,headRepository)
get() { printf '%s' "$INFO" | python3 -c 'import sys,json; x=json.load(sys.stdin)
for key in sys.argv[1].split("."): x=(x or {}).get(key)
print(x if x is not None else "")' "$1"; }
BASE=$(get baseRefName)
HEAD_REF=$(get headRefName)
HEAD_SHA=$(get headRefOid)
HEAD_OWNER=$(get headRepositoryOwner.login)
HEAD_REPO=$(get headRepository.name)
MERGEABLE=$(get mergeable)
echo "PR #$PR — $(get title)"
echo "base=$REPO:$BASE head=$HEAD_OWNER/$HEAD_REPO:$HEAD_REF ($HEAD_SHA)"
echo "state=$(get state) mergeable=$MERGEABLE ($(get mergeStateStatus)) maintainerCanModify=$(get maintainerCanModify)"
[ "$MODE" != status ] || exit 0
[ "$(get state)" = OPEN ] || { echo '错误:PR 不是 open 状态' >&2; exit 1; }
if [ "$(get isCrossRepository)" = True ] && [ "$(get maintainerCanModify)" != True ]; then
  echo '无法推送 fork：请作者更新；或在获得授权后创建保留原作者署名的维护者 PR。'
  exit 2
fi
[ -n "$HEAD_OWNER" ] && [ -n "$HEAD_REPO" ] || { echo '错误:head 仓库不可用' >&2; exit 1; }
[ -z "$(git status --porcelain)" ] || { echo '错误:工作区不干净，请保留并先处理现有工作' >&2; exit 1; }
if git show-ref --verify --quiet "refs/heads/$WORK"; then
  echo "错误:$WORK 已存在；请检查并继续已有修复，不会覆盖。" >&2
  exit 1
fi
# 使用显式 base 仓库 URL，避免 --repo 与当前 origin 不一致。
BASE_URL="https://github.com/$REPO.git"
git fetch --no-tags "$BASE_URL" "refs/pull/$PR/head"
FETCHED_SHA=$(git rev-parse FETCH_HEAD)
[ "$FETCHED_SHA" = "$HEAD_SHA" ] || { echo '错误:PR head 已变化，重新读取并审查后再准备' >&2; exit 1; }
git branch "$WORK" "$FETCHED_SHA"
git fetch --no-tags "$BASE_URL" "refs/heads/$BASE"
BASE_SHA=$(git rev-parse FETCH_HEAD)
git checkout "$WORK"
if git merge --no-edit "$BASE_SHA"; then
  echo '已与 base 同步。'
else
  if [ -n "$(git diff --name-only --diff-filter=U)" ]; then
    echo '存在冲突：保留双方有效条目，编辑后 git add 并 git commit --no-edit。'
    echo '完成后直接复核并推送，不要重新运行准备脚本。'
    git status --short
    exit 3
  fi
  echo '错误:merge 失败但没有冲突文件；检查 Git 错误，勿当作成功。' >&2
  exit 1
fi
printf '复核差异：git diff %q...%q\n' "$BASE_SHA" "$WORK"
printf '推回 head：git push %q %q\n' "https://github.com/$HEAD_OWNER/$HEAD_REPO.git" "$WORK:refs/heads/$HEAD_REF"
echo '推送后重新读取 PR，复核最新 head SHA 和检查结果，再按 skill 合并。'
