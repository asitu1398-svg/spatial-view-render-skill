# Architecture and Landscape Render Workflow

Read this reference before generating an architecture or landscape rendering. Load only the project preset that matches the current request.

## Intake manifest

Record one manifest for the whole set and one row per view.

| Field | Required content |
|---|---|
| Scheme | Stable scheme ID and revision |
| Shared use | Final presentation, study, or client iteration |
| View | `plan`, `section`, `perspective`, or `aerial-axonometric` |
| Base image | Absolute path to the fixed source for this view |
| Projection | Orthographic plan, section cut ID, perspective camera, or axonometric axes/camera |
| Locks | Project-specific structures, paths, contacts, levels, and camera anchors |
| Materials | Named material and intended location, or a supplied preset |
| Light | Time of day, weather, and one global light direction |
| People | Activity types, allowed zones, and desired density |
| Output | Requested destination and filename if supplied |

When the user requests a multi-view set:

- all views must come from the same scheme revision;
- each view must preserve its own source projection and camera;
- plan and section cuts must remain unchanged;
- perspective or axonometric camera position, direction, crop, and field of view must remain fixed;
- material, lighting, weather, planting, and human-scale decisions must remain consistent across the set.

If a base view is missing or revisions conflict, report the set as incomplete. Do not create the missing view from another drawing.

## Geometry lock map

Before calling the image tool, record the normalized image position of each visible lock (for example, `x=0.32, y=0.61`). Use the same coordinate convention when reviewing the result.

### Plan

- structure footprints and hard-edge outlines;
- source crop and plan orientation;
- project-specific roads, boardwalks, contact points, levels, and planting anchors.

### Section

- cut line and cut direction;
- ground, water, deck, platform, and structure profile where present;
- fixed level changes and vertical dimensions;
- project-specific structural and planting anchors;
- crop and orthographic projection.

### Perspective

- camera position, azimuth, height, and field of view;
- horizon and source crop;
- structure contours and visible openings;
- project-specific paths, contacts, water edges, and tree-trunk bases.

For a declared tree anchor, its visual width, occlusion, and foliage can vary only as far as the fixed base supports. Do not relocate its base to improve composition.

### Aerial axonometric

- projection type, axonometric axes, and viewing direction;
- exact image border and crop;
- building count, footprint, roof outline, height relationships, and spacing;
- podium, platform, stairs, ramps, seating, and other design-critical topology;
- water, plazas, roads, and other visible hardscape edges;
- background context that must remain subordinate to the locked design.

Do not change an axonometric into a perspective view, rotate its axes, or recenter the crop.

## Shared internal generation specification

Keep this specification specific to the supplied source and use it internally to call the image-generation tool. Never return it as the user-facing deliverable or ask the user to execute it.

```text
Use case: sketch-to-render
Asset type: [architecture or landscape visualization]
Input images: Image 1 is the edit target and sole geometry authority for the locked design geometry in this view.
Primary request: [convert this fixed view into the requested rendered view]
Projection/camera: [exact plan, section, perspective, or axonometric instructions]
Locked geometry: [all visible anchors, with directional descriptions]
Allowed changes: [materials, lighting/weather, permitted environmental context, and people only]
Material schedule: [material and location]
Lighting: [time, weather, one global direction]
People: [1.7 m adults, activities, allowed zones, no anchor occlusion]
Style: [style specified by the brief or preset; otherwise natural, coherent, and realistic]
Constraints: keep all anchors in the same 2D location and topology; preserve crop
Avoid: unrequested visual effects, uncontrolled HDR or bloom, oversharpening, ornamental clutter, and new design structures
```

Use `Constraints` to repeat the source lock on every iteration. Do not rely on an earlier generation request to carry over.

## View-specific instructions

### Plan rendering

```text
Projection/camera: true orthographic plan at the existing source crop and orientation; no tilted camera, perspective convergence, horizon, or isometric view.
Locked geometry: preserve every structure footprint, platform edge, path, contact, level, and declared planting anchor at its original image coordinates.
Rendering goal: render plan-view materials and soft cast shadows while the design linework remains traceable.
```

### Section rendering

```text
Projection/camera: true orthographic section on the source's exact cut line; no camera rotation, oblique section, depth extension, or altered level heights.
Locked geometry: preserve the ground/water/deck/platform profile, structural outlines, openings, and all fixed vertical relationships.
Rendering goal: legible cut materials and depth cues using one light direction consistent with the set.
```

### Perspective rendering

```text
Projection/camera: fixed eye-level perspective, camera approximately 1.6–1.7 m above the standing surface, same position, azimuth, crop, and field of view as the source; no lens change.
Locked geometry: preserve all structure outlines, visible paths and contacts, declared planting anchors, and source framing.
Rendering goal: a restrained architectural or landscape visualization with clear material scale and human activity.
```

### Aerial axonometric rendering

```text
Projection/camera: preserve the source's exact high aerial axonometric projection, axes, camera direction, crop, and image border; no perspective conversion, re-centering, rotation, or lens change.
Locked geometry: preserve all building count, outlines, relative positions, heights, podium and platform edges, stairs, seating, water, plazas, and roads at their original image coordinates.
Rendering goal: a coherent aerial architectural/landscape visualization with materials, atmosphere, planting, and people added only where the brief permits.
```

Use a dedicated preset when the project supplies architectural style, materials, atmosphere, and negative constraints.

## Set-wide styling

### Color

Project presets override generic palette limits. Otherwise:

- Use a natural, realistic palette with no artificial color limiting.
- Keep the palette visually coherent and appropriate to the scene.
- Preserve recognizable material colors; reject results that turn wood, metal, stone, water, or planting into one filtered tint.

### Materials

- Keep one material schedule across all views.
- Preserve material class and tone on architecture; do not turn glass facades into opaque walls unless the brief requests it.
- If wood is present, show grain along the long direction of members.
- If stone is present, give it subtle tonal variation; show gravel aggregate scale where applicable.
- Make joints, coping, edging, and transitions visible where the source and view permit.
- Keep texture scale consistent across all delivered views.

### Light and weather

- Choose one time of day and one weather state.
- Use one global light direction across the set.
- Keep shadow edges soft and plausible for the selected weather.
- Use people and object shadows as cross-checks for direction and softness.

### People

- Apply this section only when people are present or requested.
- Scale adults to about 1.7 m.
- Place people on paths, platforms, and lawns according to the brief.
- Keep people and their shadows away from locked anchor points.
- Include a plausible cast shadow consistent with the global light.

### Vegetation

- Apply this section only when vegetation is visible or requested.
- Use the vegetation types and layer count specified by the brief or matching preset; otherwise use a natural composition supported by the design and view.
- Vary height and spacing among the same species.
- Avoid repeated, cloned plant silhouettes.
- Keep any declared tree-trunk anchors exact.

### Depth

- Separate foreground, middle ground, and background using source-supported level changes, planting, and occlusion.
- Reduce contrast and detail in distant elements.
- Keep atmospheric treatment within the brief; it must not hide geometry, material logic, or the main subject.

## Revision discipline

Make one requested correction at a time. Keep the original base as the geometry target for every retry. Use a previous output only for non-geometric style feedback when the current tool supports multiple references; never treat it as the geometric authority.
