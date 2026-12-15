#!/usr/bin/env bash
# Copies the skill folders to where your agent reads skills. Read this file before running it.
# Usage:
#   ./install.sh --claude [--project]        -> ~/.claude/skills  (or ./.claude/skills)
#   ./install.sh --antigravity [--project]   -> ~/.gemini/antigravity/skills  (or ./.agents/skills)
#   ./install.sh --dest /path/to/skills
# Check your agent's current docs for the folder it uses; locations can change.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
target=""; project=0; kind=""
while [ $# -gt 0 ]; do
  case "$1" in
    --claude) kind=claude ;;
    --antigravity) kind=antigravity ;;
    --project) project=1 ;;
    --dest) shift; target="${1:?--dest needs a path}" ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac; shift
done
if [ -z "$target" ]; then
  case "$kind" in
    claude) [ $project -eq 1 ] && target="./.claude/skills" || target="$HOME/.claude/skills" ;;
    antigravity) [ $project -eq 1 ] && target="./.agents/skills" || target="$HOME/.gemini/antigravity/skills" ;;
    *) echo "Choose --claude, --antigravity or --dest PATH" >&2; exit 1 ;;
  esac
fi
mkdir -p "$target"
for d in "$here"/skills/*/; do
  name="$(basename "$d")"
  rm -rf "$target/$name"
  cp -R "$d" "$target/$name"
  echo "installed $name -> $target/$name"
done
echo "Keep all folders together: the skills refer to each other by relative path."
