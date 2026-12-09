# Brief Template — 3D Build Progression Video

Fill every `{{variable}}` before producing a plan. Delete optional blocks you don't use.
Defaults below are neutral starting points — replace them with the project's values.

---

## Settled

- Aspect: `{{ASPECT}}`  (default: 16:9)
- Brand kit: `{{BRAND_KIT}}`  (default: No brand kit)
- Target duration: `{{DURATION}}` seconds  (default: 42)

## Creative variables

- Subject: `{{SUBJECT}}`  (default: a two-storey stone house)
- Short name for titles: `{{SUBJECT_SHORT}}`  (default: The House)
- Plot / footprint: `{{PLOT}}`  (default: 20×11 m | confirm metres vs feet)
- Style: `{{STYLE}}`  (default: stylised 3D miniature | alt: realistic footage look)
- Setting region: `{{SETTING_REGION}}`  (default: Alpine | alt: Mediterranean / Nordic / any region)
- Setting details: `{{SETTING_DETAILS}}`  (default: neighbouring houses, trees, hills)
- Camera: `{{CAMERA}}`  (default: orbit one plot throughout)
- Reveal light: `{{REVEAL_LIGHT}}`  (default: golden hour)

## Audio variables

- Music: `{{MUSIC}}`  (default: warm acoustic-to-orchestral)
- SFX: `{{SFX}}`  (default: material thuds, hammer-style hits, soft whooshes)
- Captions: `{{CAPTIONS}}`  (default: short stage captions, no narration)
- Narration: `{{NARRATION}}`  (default: off | alt: English / other language)
- Voice notes: `{{VOICE_NOTES}}`  (default: — | alt: warmer / slower / accent)

---

## Flexible stage blocks

Duplicate or delete rows. Keep Ground first, Reveal last. Recompute `{{DURATION}}` and
`{{NARRATION_LINES}}` to match the final row count.

| # | Name | Action (verb) | Detail (what lands/rises) | Caption | Narration line |
|---|------|---------------|---------------------------|---------|----------------|
| 1 | Groundwork | stake, dig, pour | peg out the {{PLOT}} footprint, excavation, footing | {{cap1}} | {{line1}} |
| 2 | Walls | lay | blocks fly in / rise course by course, scaffold rises | {{cap2}} | {{line2}} |
| 3 | {{FEATURE_NAME}} | rise | {{FEATURE_DETAIL}} (the subject's distinctive element) | {{cap3}} | {{line3}} |
| 4 | Details | ripple/swing/appear | trim, door, windows, decorative details | {{cap4}} | {{line4}} |
| 5 | Roof | assemble | structure, covering, ridge, chimney | {{cap5}} | {{line5}} |
| 6 | Reveal | glow + title | {{REVEAL_LIGHT}}, glowing windows, props, title, fade | {{cap6}} | {{line6}} |

### Optional: Interior stage (insert before Reveal)

| # | Name | Action | Detail | Caption | Narration |
|---|------|--------|--------|---------|-----------|
| 5b | Interior design | open + furnish + close | roof lifts, front wall shrinks (dollhouse); camera from non-occluded side; one piece/0.5s; wall + roof return | {{capInterior}} | {{lineInterior}} |

---

## Confirm before I build (emit first, derived from an audit)

Walk every variable above (resolved / missing / ambiguous) plus these ambiguity traps — units,
specific real place, subject scope, look & audio, contradictions, out of scope — then list only
the **material** items:

```
Confirm before I build:
1. Aspect — assume 16:9; confirm?
2. Style — stylised 3D miniature or realistic footage?
3. Duration — assume {{DURATION}}s; adjust?
4. Plot — is {{PLOT}} in metres or feet, and full lot or footprint?
5. Setting — render the named place faithfully, or a generic stand-in?
6. Audio — music + SFX with captions, or narration?
[+ anything else the request left ambiguous, or any out-of-scope ask]
```

Then emit the plan below, marking any proposed value as *pending confirmation*.

## Plan output shape

```
Look:    {{STYLE}} set in {{SETTING_REGION}}; camera {{CAMERA}}.
Stages:  [numbered list from the table above]  (~{{DURATION}}s)
Sound:   {{MUSIC}} + {{SFX}}; captions {{CAPTIONS}}; narration {{NARRATION}}.
Storyboard: [honest yes/no].
Left to the director: [region, audio mode, realistic-vs-stylised overrides].
```
