#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SOURCE_DIR="$ROOT/references/source"
UPSTREAM_URL="https://github.com/Imbad0202/academic-research-skills.git"

if [ -d "$SOURCE_DIR/.git" ]; then
  git -C "$SOURCE_DIR" fetch --tags origin
  git -C "$SOURCE_DIR" merge --ff-only origin/main
else
  rm -rf "$SOURCE_DIR"
  git clone "$UPSTREAM_URL" "$SOURCE_DIR"
fi

"$ROOT/scripts/ars-status.py"
