#!/usr/bin/env bash
# Writes a version.json file for a web app or static site:
#
#   docs/rules/scripts/write-version.sh <output-path>
#
# Reads version from package.json, version.txt or the latest git tag; commit from
# `git describe --always --dirty` (falling back to CF_PAGES_COMMIT_SHA or GITHUB_SHA);
# builtAt as UTC ISO-8601. Compatible with macOS Bash 3.2.
set -euo pipefail

if [ $# -ne 1 ] || [ -z "$1" ]; then
  echo "usage: $0 <output-path>" >&2
  exit 2
fi

out="$1"

json_escape() {
  printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g'
}

read_version() {
  if [ -f package.json ]; then
    sed -n 's/^[[:space:]]*"version"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' package.json | head -n 1
    return
  fi
  if [ -f version.txt ]; then
    tr -d '\r\n' < version.txt | sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//'
    return
  fi
  git describe --tags --abbrev=0 2>/dev/null || true
}

read_commit() {
  local desc
  if desc="$(git describe --always --dirty 2>/dev/null)"; then
    printf '%s' "$desc"
    return
  fi
  local sha="${CF_PAGES_COMMIT_SHA:-${GITHUB_SHA:-}}"
  if [ -n "$sha" ]; then
    printf '%.7s' "$sha"
  fi
}

version="$(read_version)"
commit="$(read_commit)"
built_at="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

mkdir -p "$(dirname "$out")"
tmp="${out}.tmp.$$"
cat > "$tmp" <<EOF
{
  "version": "$(json_escape "$version")",
  "commit": "$(json_escape "$commit")",
  "builtAt": "$(json_escape "$built_at")"
}
EOF
mv "$tmp" "$out"
