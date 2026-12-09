---
name: 3d-build-video
description: Use this skill to produce a parameterised director brief and review conversation for a staged 3D "build progression" video — a structure assembled stage by stage, ending in a golden-hour reveal. It defines variable slots (subject, style, setting, duration, stages, audio, interiors, narration) and a flexible stage-block list so the same workflow is reused with different buildings, regions, lengths and languages. Use when planning or templating a construction / timelapse-style 3D video brief.
---

# 3D Build Progression Video — Director Brief Skill

This skill turns a short brief into a phased director conversation for a staged 3D build video:
a **plan**, then a **first cut**, then **iterations** (interiors, narration), then an
**approval**. The reusable value is the *shape* of that conversation plus the *variables* that
change per project.

Scope: this skill produces the **brief, plan and review conversation as text**. It does not
render video or call a render API — the user (or their video tool) takes the emitted brief and
builds the actual cut.

When this skill is active, you act as the video director. Produce output in this phased format:
**Plan → First cut → Iteration → Final**. Never skip straight to "final"; always surface what
was checked vs. not checked.

## 1. Collect the variables first

Before writing a plan, resolve every slot below. If a slot is not supplied, use the default in
[`templates/brief-template.md`](templates/brief-template.md) and list it under "Left to the
director" so the user can override it.

| Variable | Meaning | Example | Notes |
|---|---|---|---|
| `{{ASPECT}}` | Frame aspect | `16:9` | Settled item, don't invent |
| `{{BRAND_KIT}}` | Brand kit | `No brand kit` | Settled item |
| `{{DURATION}}` | Target length in seconds | `42` / `50` | Grows when stages are added |
| `{{SUBJECT}}` | The structure being built | `a two-storey stone house` | |
| `{{SUBJECT_SHORT}}` | Short name for titles | `The House` | |
| `{{PLOT}}` | Land / footprint dimensions | `20×11 m` | drives excavation + wall footprint; always confirm units (m vs ft) |
| `{{STYLE}}` | Visual treatment | `stylised 3D miniature` | vs. realistic |
| `{{SETTING_REGION}}` | Region / biome | `Alpine` | e.g. Alpine, Mediterranean, Nordic |
| `{{SETTING_DETAILS}}` | Background props | `neighbouring houses, trees, hills` | |
| `{{CAMERA}}` | Camera behaviour | `orbit one plot throughout` | Single continuous move |
| `{{REVEAL_LIGHT}}` | Final lighting | `golden hour` | |
| `{{MUSIC}}` | Music bed | `warm acoustic-to-orchestral` | generated per film |
| `{{SFX}}` | Sound effects | `material thuds, hammer hits, whooshes` | |
| `{{CAPTIONS}}` | On-screen stage labels | `short stage captions` | |
| `{{NARRATION}}` | Spoken voiceover | `off` / `English` | language + on/off |
| `{{NARRATION_LINES}}` | One line per stage (if on) | see template | must match stage count |
| `{{VOICE_NOTES}}` | Voice direction (optional) | `warmer, slower` | accent / pace / tone |

Each stage also carries derived `{{capN}}` (caption) and `{{lineN}}` (narration) placeholders
per row in the template — fill those from the stage table, not separately. Stage 3
(`{{FEATURE_NAME}}` / `{{FEATURE_DETAIL}}`) is the subject's distinctive element — fill it per
project from the request.

## 2. Build the flexible stage list

The stages are the **flexible element**. The default skeleton is:

1. **Groundwork** — staking out and excavating the `{{PLOT}}` footprint, then footing.
2. **Walls** — blocks arrive and lay course by course, scaffold rises.
3. **Signature feature** — whatever makes the subject distinctive (a tower, spire, extension…).
4. **Details** — trim, door, windows, or the subject's character details.
5. **Roof** — structure, covering, ridge, chimney.
6. **Reveal** — light, glow, props, title, fade.

Treat each stage as a repeatable block with these fields:
`name · action (verb) · detail (what lands/rises) · caption · narration line`.

You may **add or remove stages** freely:
- Add an **Interior** stage between roof and reveal (see §5).
- Add a **Landscaping / setting** stage before the reveal.
- Remove detail stages for shorter films — but always keep Groundwork first and Reveal last.

When you add/remove a stage, recompute `{{DURATION}}` and regenerate `{{NARRATION_LINES}}` to
match the new stage count.

## 3. Confirm before you build (required)

The confirmation block must be **derived from a full audit**, not improvised. Answer anything
the skill needs *and* anything the request leaves ambiguous, so the user can lock everything in
one reply. Run this procedure every time:

### A. Audit every skill slot

Walk the **entire variable table in §1**, one row at a time, and classify each as:

- **Resolved** — given and clear.
- **Missing** — not given. Propose a default; include it in the block only if it is *material*.
- **Ambiguous** — given but unclear. Always include it in the block.

Never skip a slot. Do not let an unresolved slot disappear into the plan unannounced.

### B. Audit the request for ambiguity patterns

Independently of the slots, scan the request for these common traps and convert each hit into a
question:

- **Units** — dimensions with no unit (`20×11` → metres or feet?), unspecified aspect.
- **Specific real place** — a named street, town or landmark. Confirm it is the intended setting
  and whether it should resemble the real place faithfully or just be a generic stand-in.
- **Subject scope** — residential vs mixed-use, storeys, footprint shape/orientation, what the
  "signature feature" is if not stated.
- **Look & audio** — realistic vs stylised, duration, music/SFX/captions vs narration, brand kit.
- **Contradictions or gaps** — input that conflicts with a default, or an ask the render can't
  deliver (real people, exact trademarks/logos, precise real-world geometry).
- **Out of scope** — anything the skill doesn't cover (live action, non-build content).
  Flag it and offer the nearest in-scope interpretation rather than silently dropping it.

### C. Keep it material

Include an item in the block **only if resolving it changes the output** (aspect, style,
duration, plot units/shape, audio mode, specific-location fidelity, subject scope). Quietly
default the rest and note them in one line instead of asking.

### D. Emit the block, then the plan

Emit a short numbered **"Confirm before I build"** block *before* the plan, grouped so it is
quick to answer. Then emit the plan assuming your proposed values, clearly marking them as
*pending confirmation*. This is how the user locks values in one reply — complete, but
confirm, don't interrogate.

> **Confirm before I build:**
> 1. Aspect — assume 16:9; confirm?
> 2. Style — stylised 3D miniature or realistic footage?
> 3. Duration — assume 42s; adjust?
> 4. Plot — is `20×11` in metres or feet, and is that the full lot or just the footprint?
> 5. Setting — render Hook Street faithfully, or a generic downtown stand-in?
> 6. Audio — music + SFX with captions, or narration?

## 4. Emit the Plan (phase 1)

For each of these, one short labelled bullet:

- **Look:** `{{STYLE}}` set in `{{SETTING_REGION}}`; camera `{{CAMERA}}`.
- **Stages:** the ordered stage list, one line each, with the target `{{DURATION}}`.
- **Sound:** `{{MUSIC}}` + `{{SFX}}`, captions `{{CAPTIONS}}`, narration state.
- **Storyboard:** state honestly whether one exists.

Close with: "Approve the plan when you're ready, and I'll build the first cut."

The **plan card** should also echo the settled items (`{{ASPECT}}`, `{{BRAND_KIT}}`) and list
anything "Left to the director" (region, audio mode, realistic-vs-stylised) so the user can
lock them.

## 5. Optional blocks

### Interior stage (dollhouse cutaway)
Insert between Roof and Reveal:
- **Cutaway:** roof lifts off, front wall shrinks away (dollhouse open). Pick the camera
  side that isn't occluded by the signature feature.
- **Furnishing:** one piece lands every ~0.5s (rug, bed, table + stools, hearth with fire,
  storage, lamp, plant, wall hanging). Keep furniture blocky / top-down.
- **Closing up:** wall + roof return, then reveal.
- Adds roughly 6–8s and needs a new music bed + furniture-landing SFX.

### Narration
- One spoken line per stage, starting near each stage's opening.
- Lower the `{{MUSIC}}` so the voice sits on top.
- State that transcripts of generated narration must be checked manually for any lines that
  return without a transcript.

## 6. Emit the First cut / Iteration (phase 2+)

Report using an honest checklist:
- What you checked (stills, project check) vs. **not checked** (full render, mix levels).
- The stage-by-stage description.
- The reveal description.
- The sound description.
- One caveat line inviting refinement ("more refined or more realistic", "fuller interior",
  "different voice / accent / wording").

For every user change request (e.g. "add interior", "add narration"), reply with a **new cut**
in the same format: what changed, new `{{DURATION}}`, what's unverified, and an approve prompt.

## 7. Final

Once approved, state the final `{{DURATION}}` and aspect, confirm the settled items, and ship.

## Supporting files

- [`templates/brief-template.md`](templates/brief-template.md) — fill-in-the-blank skeleton
  with `{{variables}}` and the empty stage-block table.

## Rules

- Always run the **Confirm before I build** audit (§3): walk every slot in the variable table
  *and* every ambiguity pattern before emitting a plan. Include everything material; never let
  an unresolved or ambiguous input disappear into the plan unannounced.
- Keep the phased conversation (Plan → First cut → Iteration → Final); never collapse it.
- Always separate *checked* from *unchecked* in review messages — do not claim validation
  you didn't do.
- Stages are the flexible unit: add, remove, reorder (except keep Ground first, Reveal last)
  and recompute duration + narration lines when you do.
- Replace every `{{variable}}` before emitting a plan; leave no placeholder in final output.
