---
name: render-realtime-eevee
description: Real-time render branch for scene films in Blender 4.2+ EEVEE Next — when to pick it, the settings that drive noise and flicker (TAA samples, shadow rays/steps, volume tiles/steps/range, light threshold), one final light-probe bake, exposure over light for brightness, volumetric shadows, alpha-cut foliage, 16-bit output with dithered encode, a test protocol and known traps.
---

# Render Branch: Real-Time (EEVEE Next)

Part of `docs/scene-film-pipeline.md`. Render TD (`render_ops`) owns these settings; look-dev (`env_artist`) and FX (`fx_artist`) work inside them.

## When to pick it
- Owner wants fast iteration: many look passes, short per-frame times, a scene the team can preview live. Why: seconds per frame instead of minutes.
- Accept approximations: screen-space effects, probe-based GI, sampled soft shadows, froxel volumes.
- Pick Cycles instead when the owner wants true GI, caustics, refraction-heavy glass/water or physically exact volumes.

## Settings that matter (and why)
- `eevee.taa_render_samples`: the main noise dial; soft shadows, volumes, DOF and motion blur all converge over these samples. Raise until a fixed crop stops improving.
- Shadows: `shadow_ray_count` and `shadow_step_count` control soft-shadow noise; `shadow_resolution_scale` controls blocky/aliased edges. Measured shadow sampling is a common grain source; ablate it first.
- Light jitter (`light.use_shadow_jitter`) gives correct soft shadows but needs enough TAA samples; off means stable but harder shadows.
- `light_threshold`: lower extends each light's influence radius; too high cuts falloff into visible rings.
- Volumes: `volumetric_tile_size` (smaller = finer, costlier), `volumetric_samples` (steps), `volumetric_start/end` (tight range around the camera path = more precision), `volumetric_sample_distribution` (more slices near camera). Visible slicing = range too wide or steps too few.
- `use_volumetric_shadows` + `volumetric_shadow_samples`: light shafts; check on vs off, they cost and can band.
- Ray tracing / Fast GI: keep off unless a test frame proves it helps; screen-space traces flicker when objects enter and leave the frame. Use film overscan if kept.
- Clamps (`clamp_surface_direct/indirect`) tame sparkle and NaN blocks; set once, keep for the film.
- Motion blur: steps and shutter are part of the noise budget; test in motion, never on a still.

## Light probes and GI
- Bake volume probes (irradiance) ONCE, after layout, assets and lights are final. Why: every scene change invalidates the bake and stale GI looks wrong.
- During iteration preview without the bake (or with a rough one) and say so in labels.
- Sphere/plane probes only where reflections matter (water, glass, polished floors); place them to cover the camera path.

## Brightness and look
- Lift brightness with exposure / view transform (one value for the whole film), never by raising the key light. Why: hot keys flatten fog and blow highlights.
- One colour transform (AgX family) and look for the whole film.
- Emissive practicals are not lights for GI unless probes are baked with them; add a real light where illumination must fall.

## Foliage and alpha
- Cut leaves with a hard alpha threshold in the shader (dithered render method), not blended transparency. Why: blended surfaces sort wrong and shimmer.
- Enable transparent shadows only on alpha-cut materials that need leaf-shaped shadows.

## Output
- Render 16-bit PNG (or EXR) frames; encode delivery with dither to 8/10-bit. Why: night skies and haze band at 8-bit.
- Fixed resolution, frame rate and colour transform before the first test; never change them mid-film.

## Test protocol
1. Pick 3–5 fixed frames covering the hardest cases (deep shadow, dense volume, foliage, bright practical, fast camera).
2. Render a fixed crop of each; measure noise (std-dev on a flat region) and time per frame.
3. Ablate one setting at a time (TAA, shadow rays/steps, volume tile/steps/range, light threshold) and keep the cheapest setting that meets the target.
4. Render a ~2 s motion test at final settings; play at real speed and diff consecutive frames for flicker and crawling noise.
5. Show labelled before/after vs the approved original; full render only on owner GO.

## Known traps
- Judging noise on one still: TAA converges per frame, but temporal flicker only shows in motion.
- Live viewport in rendered mode while final-rendering: steals GPU memory; keep the viewport in solid mode.
- Two renders in one Blender at once: crash risk; one render at a time under the render lock.
- Volume bounds with hard edges: show as walls regardless of render settings; fix the density falloff, not the sampler.
- Probe bake before the scene is final: silent stale GI.
- Default 8-bit PNG output: banding baked in before the edit.
