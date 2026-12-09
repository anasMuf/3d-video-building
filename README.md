# 3d-build-video

Plan staged 3D "build progression" videos — a structure assembled stage by stage, ending in a
golden-hour reveal. Ships as a **Zed/Claude skill** and as a **Claude plugin** (with a slash
command, a validation hook, and an MCP server).

The skill produces the **director brief and review conversation as text** — it does **not**
render video. You (or your video tool / MCP server) take the emitted brief and build the cut.

## Two artifacts

| Artifact | Build | Upload to |
|---|---|---|
| **Single skill** (`dist/3d-build-video.zip`) | `sh scripts/package-skill.sh` | Claude skill upload |
| **Plugin** (`dist/plugin/3d-build-video.zip`) | `sh scripts/build-plugin.sh` | Claude plugin (slash commands, hooks, MCP) |

Both are produced from the same canonical skill at `.agents/skills/3d-build-video/`.

## What the skill gives you

- **Phased conversation:** Plan → First cut → Iteration → Final (never collapsed).
- **Variable slots:** `{{SUBJECT}}`, `{{PLOT}}`, `{{STYLE}}`, `{{SETTING_REGION}}`, `{{DURATION}}`,
  `{{MUSIC}}`, `{{NARRATION}}`, … fill per project.
- **Flexible stage blocks:** Groundwork → Walls → Signature feature → Details → Roof → Reveal;
  grow or shrink the list, and durations / narration lines are recomputed.
- **"Confirm before I build" audit:** surfaces every missing or ambiguous input (units, named
  real places, subject scope, look/audio) in one answerable block.

## Plugin features

- **Slash command `/build-video`** — `commands/build-video.md` starts the confirm → plan → cut
  workflow. Usage: `/build-video house on Hook Street, small downtown, plot 20x11`.
- **Validation hook** — `hooks/validate_brief.py` runs on `PostToolUse` (Write/Edit/MultiEdit)
  and warns if a generated `.md` brief still contains `{{...}}` placeholders.
- **MCP server `video-tools`** — `mcp/video-tools/server.py` (Python stdlib only) exposes
  `estimate_duration(stages)` → rough seconds. Configured via `.mcp.json`.

## Repo layout

```
.agents/skills/3d-build-video/      # canonical skill (Zed layout, single source)
├── SKILL.md
└── templates/brief-template.md

plugin/                             # Claude plugin-only files
├── .claude-plugin/plugin.json
├── .mcp.json
├── commands/build-video.md
├── hooks/{hooks.json, validate_brief.py}
└── mcp/video-tools/server.py

scripts/
├── package-skill.sh                # → dist/3d-build-video.zip (single skill)
└── build-plugin.sh                 # → dist/plugin/3d-build-video.zip (plugin)
```

`dist/` is git-ignored; it is build output only.

## Install

- **As a skill (Zed or Claude):** keep `.agents/skills/3d-build-video/` in the repo, or copy it
  to `~/.agents/skills/3d-build-video/` for global use.
- **As a Claude plugin:** build and upload `dist/plugin/3d-build-video.zip` (contains
  `.claude-plugin/plugin.json` at the plugin root).

## License

MIT — see [LICENSE](LICENSE).
