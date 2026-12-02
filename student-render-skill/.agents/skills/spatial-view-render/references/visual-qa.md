# Visual QA

Use this checklist after a live render exists. Reopen every source and output; do not judge from the prompt or a tool response. A matching project preset adds or overrides project-specific style checks; geometry and camera locks always apply.

## Geometry gate

Every item must pass before the image can be called a successful render:

- [ ] Source identity and scheme revision match the manifest.
- [ ] Crop, orientation, and projection match the source.
- [ ] All declared building, tower, platform, seating, and structure counts remain unchanged.
- [ ] Structure footprints, outlines, profiles, heights, and relative positions remain unchanged.
- [ ] Roads, paths, plazas, water edges, and other declared contacts retain position and topology.
- [ ] Every declared tree, tree trunk, or other living anchor remains fixed.
- [ ] Perspective eye height and camera, or axonometric projection and axes, match the source.
- [ ] No design-critical bridge, structure, retaining edge, shoreline, or planting bed appears unless the user explicitly requested it.
- [ ] A requested contextual background remains subordinate and does not replace or obscure the locked design.

Treat a changed structure count, shifted contact, moved trunk, altered level, different projection, or different camera as a failure even if the image is attractive.

## Style gate

Use the project preset when it supplies a different palette, material schedule, atmosphere, or negative list.

- [ ] The palette follows the brief or matching preset; otherwise it is natural and realistic with no artificial color limiting.
- [ ] Material colors remain discernible rather than being removed by a filter.
- [ ] Every material matches the requested or preset schedule and keeps its intended surface character.
- [ ] If wood is present, grain follows the long direction of members.
- [ ] If stone is present, tonal variation is subtle and joints and edges are legible.
- [ ] One consistent global light direction governs shadows and highlights.
- [ ] Shadow edges are soft and appropriate to the weather.
- [ ] When people are present, adults are approximately 1.7 m and stay within plausible activity zones.
- [ ] When people are present, they do not hide locked anchors and have coherent cast shadows.
- [ ] If planting is requested, the required vegetation layers are present where the design supports them.
- [ ] If planting is requested, same-species plants vary in height and spacing without cloned repetition.
- [ ] Foreground, middle ground, and background are distinguishable.
- [ ] Distant contrast and detail are reduced without milky haze.
- [ ] No unrequested HDR glow, bloom, aggressive sharpening, or sky dominance; requested bloom and edge falloff remain atmospheric and do not hide geometry.

## Set consistency

Apply this gate when two or more views are delivered.

- [ ] All supplied views show the same material schedule.
- [ ] Texture scale and planting palette agree across views.
- [ ] Time of day, weather, and global light direction agree.
- [ ] If people appear in multiple views, adult scale and human activity language agree.
- [ ] Foreground/middle-ground/background treatment feels like one visual system.

## Review sheets

When Python and Pillow are available, run:

```text
<python> scripts/make_review_sheets.py \
  --pair <view-label> <source-image> <render-image> \
  --out-dir <review-directory> --strict
```

The script creates:

- `*-compare.png`: labeled source and render side by side;
- `*-overlay.png`: render resized to source dimensions and blended 50/50;
- `*-source-grid.png` and `*-render-grid.png`: normalized 10% grids for anchor comparison.

If the script is unavailable, inspect the images directly at full resolution. The script is only a diagnostic aid; visual anchor inspection remains required.

## Stop and report

Stop rather than substitute or overstate success when:

- a requested base image is missing;
- source revisions conflict across the set;
- target materials or the single lighting/weather specification is missing and no matching preset supplies them;
- no live image-generation path is available;
- the live tool fails and there is no verified alternative;
- a locked anchor still moves after two targeted corrections;
- the final file cannot be reopened.

Report the missing input or failed condition, which views passed, which anchors changed, and which files are only drafts or review documents.
