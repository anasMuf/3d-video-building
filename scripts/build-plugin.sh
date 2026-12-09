#!/usr/bin/env sh
# Build a Claude PLUGIN zip.
#
# Output layout (top-level folder = plugin root):
#   3d-build-video/
#   ├── .claude-plugin/plugin.json
#   ├── .mcp.json
#   ├── commands/build-video.md
#   ├── hooks/{hooks.json, validate_brief.py}
#   ├── mcp/video-tools/server.py
#   └── skills/3d-build-video/{SKILL.md, templates/...}
#
# Sources: plugin/ (plugin-only files) + .agents/skills/3d-build-video (canonical skill).
set -eu

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
NAME="3d-build-video"
SRC_SKILL="$ROOT/.agents/skills/3d-build-video"
SRC_PLUGIN="$ROOT/plugin"
OUT_ROOT="$ROOT/dist/plugin"
OUT="$OUT_ROOT/$NAME"

rm -rf "$OUT_ROOT"
mkdir -p "$OUT"

# 1. plugin source files (including dotfiles: .claude-plugin, .mcp.json)
cp -R "$SRC_PLUGIN/." "$OUT/"

# 2. canonical skill, placed under skills/<name>/
mkdir -p "$OUT/skills/$NAME/templates"
cp "$SRC_SKILL/SKILL.md" "$OUT/skills/$NAME/SKILL.md"
cp -R "$SRC_SKILL/templates/." "$OUT/skills/$NAME/templates/"

# 3. zip so the top-level folder is the plugin root
( cd "$OUT_ROOT" && zip -qr "$NAME.zip" "$NAME" )

echo "Built: $OUT_ROOT/$NAME.zip"
