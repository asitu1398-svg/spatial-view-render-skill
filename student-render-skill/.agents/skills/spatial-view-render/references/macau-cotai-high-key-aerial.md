# Macau Cotai High-Key Aerial Preset

Read this preset when rendering the Macau Cotai high-rise hotel complex and European architecture ensemble from a fixed Rhino white-model aerial axonometric view. Use the supplied image as the sole design-geometry authority.

## Fixed project brief

| Field | Preset |
|---|---|
| Location | Cotai, Macau, China |
| Climate | Subtropical monsoon |
| Program | High-rise hotel complex, European architecture ensemble, water, paved plazas |
| View | High aerial axonometric |
| Default time and weather | 4 pm in November; clear sky with light thin cloud; warm directional afternoon sunlight with distinct cast shadows and readable light/shade |
| Final canvas | Exactly 1332 × 881 px |
| Camera | Preserve the source camera position, projection, viewing angle, and crop completely |

Time, weather, and human activity may be varied when the user requests it. The material schedule, camera, projection, crop, and locked design geometry are not variable unless the user explicitly requests a material variation.

## Geometry lock

Before generation, inspect the source and record the visible coordinates of:

- every building outline and roof edge;
- tower count, relative position, height relationship, and spacing;
- podium and base-platform extent;
- all stairs and level changes;
- curved amphitheatre or grandstand seating geometry;
- water edges, plaza boundaries, roads, and other visible hardscape;
- the source image border, axonometric axes, and crop.

Do not add, delete, move, rotate, mirror, widen, shorten, or reinterpret any design structure. Do not change the projection to perspective or a different isometric angle. A different camera or crop is a failed render even when the image looks better.

The default environment described under Appearance is mandatory. Surrounding roads, lane markings, lawns, small street trees, sky, and simple pale massing blocks may provide environmental depth outside the locked model. They must not replace, hide, or alter the hotel towers, podium, stairs, seating, plazas, or water geometry.

Existing low-rise or European architecture shown in the source remains part of the locked model: preserve its count and massing, but render it as simplified pale massing without inventing ornate facade detail.

The negative instruction “no new structures” applies to the DESIGN MODEL ONLY. It does not prohibit the mandatory background context, and it explicitly does not prohibit environmental planting — abundant street trees, lawns, green belts, shrubs, pocket parks and podium/roof greenery must be added, since the base white model contains none. Such environment and vegetation are not part of the design scheme and must never be mistaken for new design structures.

Apply edge dissolution only as a peripheral tonal effect. The bloom and luminous atmosphere must not blur, erase, or relocate a locked building silhouette, structural junction, or camera boundary.

## Appearance

### Competition style

- High-key architectural competition visualization with a soft luminous bloom at the upper left; gentle edge falloff only at the outer frame.
- Photoreal aerial ground base richly colored with vegetation, roads and landscape, paired with pale, luminous building masses.
- A refined low-saturation natural palette: soft sage and eucalyptus greens, dusty blue, pale teal water, warm sand, pale stone and soft terracotta accents, gentle grey-blue glass. Keep all tones gentle and desaturated, never harsh or neon, but give the BUILDINGS subtle lively color variation too: faint warm-cool shifts on the white lattice towers, soft grey-blue sky reflections in the glass, warm pale stone at the base, so the architecture feels naturally colored rather than flat sterile white. Colors must blend harmoniously across building, ground and planting so no single element jumps out. Do not wash out into flat pale white and do not use heavy or oppressive grading. Warm directional sunlight with readable but soft cast shadows and bright lit faces for a natural outdoor render feel.

### Material schedule

- Hotel towers: white parametric lattice/mesh skin with fine grid pattern, pale and luminous, light translucent glass where glazing is visible. Add subtle realistic structural steel detailing within the lattice facade — fine silver-grey to pale warm-grey matte steel mullions, slender columns, diagonal braces and small visible joint nodes — so the grid reads as a believable engineered steel structure rather than a flat printed pattern. Keep the steel low-saturation and light in value, integrated into the pale envelope, so it adds realism without turning the building dark or industrial. This steel detailing is a SURFACE/CLADDING layer only: it must NOT change the locked silhouette, tower count, massing or roof profile. Never opaque concrete, cement, dark solid, wood, or rattan.
- Podium/base: pale stone and warm light concrete. Metal: dark matte.
- Paving: light grey granite with visible texture. Grass: muted sage green. Water: soft dusty teal with subtle reflections.
- Overall palette: low-saturation, gentle and varied — sage, eucalyptus, dusty blue, warm sand, pale stone, soft terracotta, grey-blue glass; colorful and alive but never harsh or neon.

### Environment (default, not optional)

- Always include a photoreal aerial-style ground: divided roads with clear lane markings, curbs and medians; landscaped green belts; lawn areas; rows of street trees of varied species and heights planted naturally along roads and plazas; shrubs and planted medians; pocket parks and podium/roof greenery where visible. Add vegetation in a natural believable way — trees grouped along roads and around the site, lawns and planting beds following the landscape layout, varied in height and green tone, never random scattered dots and never obscuring the architecture. The landscape reads as soft, natural and harmonious in muted greens, sand and pale-stone tones, blending gently with the buildings, never sparse and never harshly saturated.
- Surrounding context buildings are simple white massing blocks, subordinate to the locked hotel towers. Color and richness come from the landscape and ground, not from the context buildings. Do not generate ornate European facades.

### People

- Optional at aerial scale; when present, keep them tiny, natural, and never obscuring locked geometry. Shadows consistent with the single light direction.

## Internal generation specification

Adapt the source-specific lock descriptions and send the following directions directly to the image-generation tool. Do not display them to the user as the result and do not ask the user to copy or execute them:

```text
Use case: sketch-to-render
Asset type: architectural competition aerial axonometric
Input images: Image 1 is the edit target and sole geometry authority for the locked design model; surrounding environment may be simplified only as specified below.
Primary request: Render this fixed Rhino white-model aerial axonometric of the Macau Cotai high-rise hotel complex and its locked low-rise European architecture ensemble as a high-key architectural competition presentation image; preserve their massing while rendering the low-rise facades as simplified pale masses.
Project/location: Cotai, Macau, China; subtropical monsoon climate; high-rise hotel complex, European architecture ensemble, water, and paved plazas.
Camera: preserve the exact high aerial axonometric camera, projection, viewing angle, image border, crop, and 1332 × 881 framing.
Lighting/weather: 4 pm in November; clear sky with light thin cloud; clear warm directional afternoon sunlight from the upper left at a natural believable angle; one consistent global light direction with clearly readable but soft-edged cast shadows, bright lit faces and gently shaded faces; subtle specular highlights on glass; warm natural outdoor light that visibly models the building volumes yet blends softly into the scene — avoid flat uniform overcast light and avoid harsh high-contrast dramatic lighting.
Strict locked geometry: preserve every building outline, the exact tower count and placement, podium and base platform, all stairs, curved amphitheatre or grandstand seating, water edges, plaza boundaries, roads, and source framing. Do not add, remove, move, resize, rotate, or reinterpret any design structure; contextual white massing is allowed only under Environment. Do not change the axonometric projection. The no-new-structures rule applies to the DESIGN MODEL ONLY — abundant environmental planting and photoreal ground context are explicitly permitted and required.
Style: natural realistic architectural competition visualization with a gentle warm luminous glow at the upper left and slight edge falloff only at the outer frame; a refined low-saturation natural palette — muted sage and eucalyptus greens, dusty blue, pale teal water, warm sand, pale stone and soft terracotta accents, gentle grey-blue glass; give the buildings subtle lively low-saturation color variation (faint warm-cool shifts on the white lattice, soft grey-blue sky reflections in the glass, warm pale stone at the base) so the architecture feels naturally colored rather than flat sterile white; keep all tones soft and desaturated, never harsh or neon; building, ground and planting blend harmoniously with no element jumping out; natural realistic outdoor render feel; never wash out into flat pale white and never use heavy or oppressive grading.
Materials: white parametric lattice or mesh skin with fine grid pattern for hotel towers, pale and luminous, with light translucent glass and realistic sky reflections where glazing is visible; add subtle realistic structural steel detail inside the grid — fine silver-grey to pale warm-grey matte steel members, slender vertical mullions, diagonal braces and small joint nodes — so the facade reads as a credible engineered steel structure; keep the steel low-saturation and light so it blends into the pale high-key envelope and never becomes dark or industrial; this steel detail is a SURFACE layer only and must not alter the locked silhouette, tower count, massing, roof profile or camera. Never opaque concrete, cement, dark solid, wood, or rattan. Pale stone and warm light concrete for podium and base; dark matte metal; light grey granite paving with visible texture; muted sage-green grass; soft dusty-teal water with subtle reflections.
Environment: mandatory photoreal aerial-style ground — divided roads with clear lane markings, curbs and medians; abundant landscaped green belts; dense lawn areas; rows of mature street trees of varied species and heights; shrubs and planted medians; pocket parks and podium/roof greenery where visible; a richly colored subtropical landscape. Surrounding context buildings are simple white massing blocks subordinate to the locked hotel towers; color and richness come from the landscape and ground, not from the context buildings; no ornate European facades.
Vegetation: natural believable subtropical planting across the available ground and podium areas — rows of street trees planted along roads and plazas, landscaped medians, green belts, lawns, shrub groups, courtyard planting and podium/roof greenery where visible; arrange trees and planting to follow the site layout realistically rather than as random dots; varied tree heights, canopy shapes and muted green tones from sage to soft olive with subtle variation between species; layered, gentle and harmonious, blending with the buildings, with no cloned repetition and no obscuring of locked geometry.
People: optional at aerial scale; when present, keep them tiny and natural at approximately 1.7 m scale, never obscuring locked geometry, with shadows consistent with the single light direction.
Quality: photorealistic, physical materials, global illumination, distinct directional sunlight with defined cast shadows, ambient occlusion, high dynamic range, crisp fine detail at the fixed canvas; richly render the fine lattice, reflective glazing, textured paving, varied vegetation and layered landscape so the result looks fully finished with soft, lively color variation, never flat, sparse, monochrome or simplified.
Constraints: change only materials, lighting, weather, atmosphere, planting, permitted environmental context, and human activity within this brief; keep every structural silhouette and relative position fixed; edge falloff must not dissolve locked silhouettes.
Avoid: sparse or missing vegetation, flat colorless ground, flat uniform lighting, monochrome or single-tone coloring, washed-out pale white everywhere, harsh or oversaturated neon colors, opaque cement or concrete tower facades, dark oppressive elevations, wood-brown building cladding, rattan, ornate European facade detailing, structural changes, geometry drift, camera changes, added or deleted design components, malformed people, text, watermark, low resolution.
```

If a generator returns a different pixel size at the same aspect ratio, uniformly resize to 1332 × 881. If the aspect ratio differs, reject or re-render without stretching. Do not crop, outpaint, or reframe to reach the target size.

## Preset QA

All generic checks in [visual-qa.md](visual-qa.md) still apply. In addition:

- [ ] Final canvas is exactly 1332 × 881.
- [ ] Axonometric angle, axes, and crop match the source.
- [ ] Tower count, placement, silhouette, and relative heights match the source.
- [ ] Podium, base platform, stairs, and curved seating topology are unchanged.
- [ ] No design structure is added, removed, moved, or resized.
- [ ] Hotel towers read as white parametric lattice or mesh with fine grids and luminous translucent glazing, with subtle low-saturation steel structural detail (fine mullions, braces and joint nodes) that looks engineered and realistic but stays light and integrated — never dark industrial steel, opaque concrete, cement, wood, or rattan; the steel detail has not changed the locked silhouette, tower count or massing.
- [ ] Existing low-rise or European architecture preserves its locked massing but reads as simplified pale massing without invented ornate facades.
- [ ] The mandatory surrounding context uses simple white massing blocks, roads, lawns, and small street trees without replacing the locked model.
- [ ] Haze never hides a locked silhouette or structural junction.
- [ ] Upper-left bloom and edge falloff remain atmospheric effects and do not dissolve locked building edges.
- [ ] The image remains high-key with a low-saturation but lively and varied palette (muted sage, dusty blue, warm sand, pale stone, soft terracotta) and clear material contrast — it is neither washed out into flat pale white nor harshly oversaturated.
- [ ] Directional sunlight produces readable cast shadows and lit/shaded face contrast; the image is not flat uniformly lit.
- [ ] Vegetation is abundant, lush and varied — rows of street trees, lawns, green belts and podium greenery — not sparse or missing.
- [ ] Street trees and lawn patches are natural and varied; people, when present, are tiny at aerial scale with coherent shadows.

Stop and report rather than claiming success when the fixed camera or structure count has drifted after two targeted corrections.
