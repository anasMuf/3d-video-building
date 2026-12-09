#!/usr/bin/env sh
# Build a Claude-compatible SKILL zip.
#
# Claude expects (single-skill upload):
#   3d-build-video.zip
#   └── 3d-build-video/          <- one top-level folder
#       ├── SKILL.md             <- directly inside it
#       └── templates/...
#
# The canonical skill lives at .agents/skills/3d-build-video/ (Zed layout);
# this script copies it into dist/ with the flat structure above.
set -eu

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$ROOT/.agents/skills/3d-build-video"
NAME="3d-build-video"
DIST="$ROOT/dist"

rm -rf "$DIST/$NAME" "$DIST/$NAME.zip"
mkdir -p "$DIST/$NAME"
cp "$SRC/SKILL.md" "$DIST/$NAME/SKILL.md"
cp -R "$SRC/templates" "$DIST/$NAME/templates"

( cd "$DIST" && zip -qr "$NAME.zip" "$NAME" )

echo "Built: $DIST/$NAME.zip"
