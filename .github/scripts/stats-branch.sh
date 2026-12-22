#!/usr/bin/env bash
# Execute scripts from the trusted workflow checkout, never from the data branch.
set -euo pipefail
test "${GITHUB_REPOSITORY:-}" = "1n50mn14c933k/MEDIA_KOLFAT"
worktree="${RUNNER_TEMP:?}/kolfat-stats"
downloads=(download-ledger.json download-dashboard.svg download-dashboard-history.json download-count-windows.svg download-count-linux.svg download-count-macos.svg)
visitors=(repository-visitors.json repository-visitors-weekly.svg repository-pageviews-weekly.svg)
case "${1:-}" in
  load)
    git fetch --no-tags --depth=1 origin refs/heads/automation/stats
    git worktree add --detach "$worktree" FETCH_HEAD
    test -d "$worktree/assets"
    test ! -L "$worktree/assets"
    test -d assets
    test ! -L assets
    for asset in "${downloads[@]}" "${visitors[@]}"; do
      test -f "$worktree/assets/$asset"
      test ! -L "$worktree/assets/$asset"
      cp -- "$worktree/assets/$asset" "assets/$asset"
    done
    ;;
  publish)
    case "${2:-}" in
      downloads) files=("${downloads[@]}"); message="chore(stats): refresh download dashboard" ;;
      visitors) files=("${visitors[@]}"); message="chore(stats): refresh rolling 14-day traffic" ;;
      *) exit 2 ;;
    esac
    for asset in "${files[@]}"; do
      test -f "assets/$asset"
      test ! -L "assets/$asset"
      cp -- "assets/$asset" "$worktree/assets/$asset"
      git -C "$worktree" add -- "assets/$asset"
    done
    if git -C "$worktree" diff --cached --quiet; then exit 0; fi
    git -C "$worktree" -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" commit -m "$message"
    gh auth setup-git --hostname github.com
    git -C "$worktree" push origin HEAD:refs/heads/automation/stats
    ;;
  *) exit 2 ;;
esac
