#!/usr/bin/env bash
# 只读入口：用 scan_prs.py 扫描，--diff 仅输出指定 PR 的 diff。
set -euo pipefail
SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
REPO=""
DIFF=""
ARGS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --repo|--diff|--pr|--limit)
      [ $# -ge 2 ] && [[ "$2" != --* ]] || { echo "错误: $1 缺少值" >&2; exit 1; }
      case "$1" in
        --repo) REPO="$2" ;;
        --diff) DIFF="$2" ;;
        *) ARGS+=("$1" "$2") ;;
      esac
      shift 2 ;;
    --json|--no-link-check) ARGS+=("$1"); shift ;;
    -h|--help)
      echo 'triage.sh [--repo owner/name] [--pr N] [--limit N] [--json] [--no-link-check] [--diff N]'
      exit 0 ;;
    *) echo "未知参数: $1" >&2; exit 1 ;;
  esac
done
for tool in gh python3 curl; do
  command -v "$tool" >/dev/null || { echo "错误:未找到 $tool" >&2; exit 1; }
done
gh auth status >/dev/null 2>&1 || { echo '错误:gh 未认证' >&2; exit 1; }
if [ -z "$REPO" ]; then
  REPO=$(gh repo view --json nameWithOwner --jq .nameWithOwner)
fi
if [ -n "$DIFF" ]; then
  exec gh pr diff "$DIFF" --repo "$REPO"
fi
exec python3 "$SCRIPT_DIR/scan_prs.py" --repo "$REPO" "${ARGS[@]}"
