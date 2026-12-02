# Reproduction input

## Fixture

| Field | Value |
|---|---|
| File | `cotai-hotel_aerial-axonometric_base.png` |
| Dimensions | 964 x 1012 |
| Format | PNG |
| SHA-256 | `7c740c35ca363437a9c037bf3f2d0a90525338a9a9238f8d42f218645a993b3b` |
| View | High aerial axonometric |
| Scheme | Macau Cotai hotel complex, author-provided test revision |

The image is the actual fixed base supplied by the author for the two tests recorded in `../../tests/test-log.md`.

## Reproduction procedure

1. Attach `cotai-hotel_aerial-axonometric_base.png` as the fixed base image.
2. In Codex, invoke:

```text
Use $spatial-view-render to render this fixed aerial axonometric base view.
Preserve the source camera, projection, crop, image dimensions, building count,
tower height relationships, podium, stairs, curved pool and seating, roads,
water contacts, and all visible design geometry. Use a high-key architectural
presentation style with pale lattice and glass towers, light stone bases,
subdued water, directional afternoon sunlight, clear weather, subtropical
planting, and restrained human activity.
```

3. Save the generated image under `../output/` with a new filename.
4. Reopen the input and output at full resolution.
5. Check that the output has the same `964 x 1012` dimensions, camera, projection, crop, structure count, and anchor positions.

## Acceptance criteria

- Output size is exactly 964 x 1012.
- The source axonometric axes, viewing direction, and crop remain unchanged.
- Two primary tower forms, their high/low relationship, and spacing remain unchanged.
- The podium, foreground platform, stairs, curved pool, amphitheatre seating, and roads remain in their original positions and topology.
- Materials, lighting, weather, landscape, and people are coherent and do not obscure locked anchors.
- The output is reopened and visually checked before being recorded as Passed.

The original model or tool version and generation seed are not part of the supplied files. A rerun can reproduce the test procedure and acceptance checks, but exact pixel-for-pixel identity is not guaranteed.
