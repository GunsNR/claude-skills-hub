#!/usr/bin/env bash
# Create a new video project from the Remotion template.
#   bash scripts/new_project.sh ~/videos/acme-roofing-leadgen
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
DEST="${1:?usage: new_project.sh <project-dir>}"
if [ -e "$DEST/src/plan.json" ]; then
  echo "Project already exists at $DEST (not overwriting)."; exit 1
fi
mkdir -p "$DEST"
cp -R "$HERE/../assets/remotion-template/." "$DEST/"
rm -f "$DEST/node_modules"   # never copy a linked node_modules
mkdir -p "$DEST/work" "$DEST/out" "$DEST/public/img" "$DEST/public/fonts"
cd "$DEST"
echo "Installing Remotion (first time takes 1-3 minutes)..."
npm install --no-audit --no-fund --loglevel=error
echo "Project ready: $DEST"
echo "Next: fetch fonts, prep images, write work/script.json + src/plan.json (see SKILL.md)."
