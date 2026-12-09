# 3d-build-video — Zed agent skill

A **template skill** for planning staged 3D "build progression" videos: a structure assembled
stage by stage, ending in a golden-hour reveal.

The skill produces the **director brief and review conversation as text** — it does **not**
render video or call a render API. You (or your video tool) take the emitted brief and build the
cut.

## What it gives you

- A **phased conversation**: Plan → First cut → Iteration → Final (never collapsed).
- **Variable slots** (`{{SUBJECT}}`, `{{PLOT}}`, `{{STYLE}}`, `{{SETTING_REGION}}`, `{{DURATION}}`,
  `{{MUSIC}}`, `{{NARRATION}}`, …) you fill per project.
- A **flexible stage-block list** (Groundwork → Walls → Signature feature → Details → Roof →
  Reveal) you can grow or shrink; durations and narration lines are recomputed automatically.
- A required **"Confirm before I build"** audit that surfaces every missing or ambiguous input
  (units, named real places, subject scope, look/audio) in one answerable block.

## Structure

```
.agents/skills/3d-build-video/
├── SKILL.md                     # the skill instructions
└── templates/
    └── brief-template.md        # fill-in-the-blank brief + stage table
```

## Using it

This is a template — **fill every `{{variable}}` before producing a plan.** When the skill is
active, an agent acts as the video director and follows `SKILL.md`.

### Install

- **Project-local:** keep it at `.agents/skills/3d-build-video/` in your repo (as here).
- **Global (all projects):** copy the folder to `~/.agents/skills/3d-build-video/`.

Zed auto-discovers skills on the next conversation.

## License

MIT — see [LICENSE](LICENSE).
