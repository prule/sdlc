#!/usr/bin/env bash
# Decides whether a branch needs only the light checks: format and docs (the rule is in rules/core.md).
#
#   light-checks.sh [regex]
#
# Exits 0 when every file changed since origin/main is Markdown, an image (png, svg, ico, icns,
# jpg, jpeg, webp), a workflow in .github/workflows/ or root portfolio.json.
# Anything else fails, so every check runs: no changes, another file or a git error.
# The regex (grep -E, on paths from the repo root) names changed paths that the tests, the build or
# a scan read, which need every check: light-checks.sh '^(src|content)/'
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

# Committed, uncommitted and untracked. --no-renames lists a renamed file's old path too.
since_main=(git diff --name-only --no-renames -z --merge-base origin/main)
changed="$({ "${since_main[@]}" HEAD && "${since_main[@]}" && git ls-files -z --others --exclude-standard; } | tr '\0' '\n')"
[ -n "$changed" ] || exit 1

if grep -qvE '\.(md|png|svg|ico|icns|jpe?g|webp)$|^\.github/workflows/[^/]+\.ya?ml$|^portfolio\.json$' <<< "$changed"; then exit 1; fi
if [ -n "${1:-}" ]; then
  # grep exits 1 for no match and 2 for a bad regex, which must not pass as "no match".
  found=0
  grep -qE -- "$1" <<< "$changed" || found=$?
  [ "$found" -eq 1 ]
fi
