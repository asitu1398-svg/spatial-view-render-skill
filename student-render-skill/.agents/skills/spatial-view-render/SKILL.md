---
name: spatial-view-render
description: Create consistent architecture and landscape renderings from fixed Rhino or design base views while preserving geometry, projection, and camera framing. Use when the user asks to render plans, sections, perspectives, or aerial axonometric views, including requests phrased as "帮我渲染"; not for inventing unseen design geometry.
---

# Spatial View Render

Turn fixed architecture and landscape design views into rendered presentation images or a consistent set. Treat the supplied base image as the geometry authority: change only appearance, lighting, weather, environmental atmosphere, permitted background context, and human activity within the user's brief.

## Execution contract

This skill is an image-generation execution workflow, not a prompt generator.

- When invoked for a render request, perform the tool preflight and call a live image-generation tool.
- Never return an image-generation prompt, prompt template, or instructions for the user to run elsewhere as the result.
- Never ask the user to copy, paste, rewrite, or manually execute an internal generation specification.
- Use project presets and generation specifications only as internal instructions for the agent and its image tool.
- If no live image-generation path is available, report the exact blocker and stop. A prompt or dry-run is not a substitute for a rendered image.

## Required sequence

### 1. Verify the image-generation path

Check the current session before asking the user to wait or before rendering:

1. Use the built-in `image_gen` tool when it is actually exposed. For an edit of a local base image, load that image with `view_image` first so it is available in conversation context.
2. If the built-in tool is unavailable, check whether the installed `imagegen` fallback CLI and its required runtime are available at `$CODEX_HOME/skills/.system/imagegen/scripts/image_gen.py` (`~/.codex/skills/.system/imagegen/scripts/image_gen.py` when `CODEX_HOME` is unset).
3. Use that CLI fallback only when the user explicitly chooses or confirms it. Verify a working Python runtime, network access, and `OPENAI_API_KEY`. Run a no-cost `--dry-run` before the live call. Never request a secret in chat.
4. If neither path is usable, stop before generating and report the exact missing condition.

Do not infer availability from an earlier session. Do not invent tool names, paths, model names, or success. A dry-run, prompt, error message, or partially written file is not a completed image. A render counts as successful only after a live call produces a file and that file is reopened for inspection.

### 2. Build the render brief

Inspect every supplied source image and collect:

- scheme ID and revision;
- target view type: plan, section, perspective, and/or aerial axonometric;
- one corresponding fixed base image for each requested view;
- projection or camera information;
- target materials for prominent surfaces, unless supplied by a project preset;
- one time of day and weather condition;
- human activity program, if any;
- the locked anchors visible in each view.

Render only the views the user requests. When the user explicitly requests a multi-view set, require a corresponding base view from the same scheme revision for each view. Never extrapolate a missing plan, section, perspective, or aerial merely to complete a set. Stop if a requested view has no usable base.

If a base or image-generation path is missing, or a required target material is absent and not supplied by the matching preset, report what is missing instead of substituting a different design or pretending the render succeeded.

Use the intake and internal generation guidance in [references/render-workflow.md](references/render-workflow.md). Use a project preset when one matches the request:

- For the Macau Cotai high-rise hotel white-model massing blocks rendered as a high-key aerial axonometric with lush planting, vivid natural color and directional sunlight, read [references/macau-cotai-high-key-aerial.md](references/macau-cotai-high-key-aerial.md).

### 3. Lock geometry before styling

Identify and mark the fixed anchors in each source:

- source crop, orientation, projection, and camera;
- structure footprints and profiles;
- project-specific anchors declared in the brief, such as tower count and placement, podium, stairs, seating, tree trunks, roads, boardwalks, or waterfront contacts;
- section cut location and fixed vertical dimensions, when applicable;
- perspective or axonometric camera position, direction, crop, field of view, and projection.

Use the source image as the edit target or as the primary geometric reference. Repeat the locked anchors in every internal generation request and in every targeted revision. Do not add, remove, straighten, widen, or reconnect design-critical geometry.

AI image generation can drift even when instructed to preserve structure. Exact preservation is a verification claim, not a text-instruction claim. Reopen and compare every output before describing its geometry as preserved.

### 4. Render the views

Create each view from its own base image. Use the shared style and the view-specific internal generation templates in [references/render-workflow.md](references/render-workflow.md). These templates must be executed by the agent and never returned as the user deliverable.

Keep the whole set on one visual specification:

- the palette specified by the brief or matching preset; otherwise use a natural, realistic palette with no artificial color limiting;
- one consistent light direction and one weather condition;
- one material schedule;
- one human scale when people are present and one planting palette when vegetation is present;
- consistent foreground-to-background atmospheric falloff.

Generate one view at a time. For corrections, restart from the original base and name the single change. Never feed an already drifted render back as the geometry authority.

A project preset may override generic appearance defaults, including palette, materials, vegetation, weather, atmosphere, and effect treatment. Its fixed camera, crop, structure count, and geometry remain mandatory.

### 5. Inspect and iterate

Reopen every render and inspect it against the source and the rest of the set. When a Python runtime with Pillow is available, create labeled side-by-side, overlay, and normalized-grid review images:

```text
<python> scripts/make_review_sheets.py \
  --pair <view-label> <source-image> <render-image> \
  --out-dir <review-directory> --strict
```

Use the review images as diagnostics, not as rendered deliverables. Complete the checks in [references/visual-qa.md](references/visual-qa.md).

After two consecutive revisions that still move a locked anchor or change its topology, stop regenerating and report the failed anchors and the source that triggered the failure.

### 6. Deliver

Preserve the user's folder and filename convention when given. Otherwise save beside the sources as:

```text
<scheme-id>/<scheme-id>_<view>_<revision>.png
```

Do not overwrite existing images unless the user requests replacement.

Report:

- final file paths, grouped by view;
- the actual image-generation path used;
- material, lighting, and weather specification;
- which views were supplied versus successfully rendered;
- geometry and set-consistency QA status;
- any unresolved discrepancy.

Link to real local files using absolute paths. Do not present review sheets as final renderings unless the user asks for them.
