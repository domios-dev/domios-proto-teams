---
name: render-offline-cycles
description: Offline maximum-fidelity render branch for scene films in Blender Cycles path tracing — when to pick it, samples with adaptive threshold, denoiser choice and its temporal risks, light-path bounces and clamps, firefly control, volume cost, a per-frame time budget measured on a test frame before committing, GPU tiling, 16-bit/EXR output, deterministic seeds, a test protocol and known traps.
---

# Render Branch: Offline (Cycles Path Tracing)

Part of `docs/scene-film-pipeline.md`. Render TD (`render_ops`) owns these settings; look-dev (`env_artist`) and FX (`fx_artist`) work inside them.

## When to pick it
- Owner wants maximum fidelity: true global illumination, soft area shadows, glass/water refraction, caustics, physically correct volumes.
- Owner accepts minutes per frame and fewer look iterations. Why: every change costs a re-render of test frames.
- Pick EEVEE instead when iteration speed matters more than physical accuracy.

## Settings that matter (and why)
- `samples` + `adaptive_threshold` (+ `adaptive_min_samples`): adaptive stops converged pixels early; the threshold sets the noise floor, samples set the ceiling. Tune the threshold first.
- `time_limit` per frame is a safety cap, not a quality setting; frames that hit it are noisier than their neighbours.
- Denoiser: OpenImageDenoise (best quality, GPU-capable) or OptiX (fastest, NVIDIA). Feed albedo + normal passes. Pick one and keep it for the film.
- Denoiser temporal risk: each frame is denoised alone, so low-sample regions (dark corners, volumes, glossy reflections) turn into blotches that crawl between frames. Fix with more samples or a lower threshold there, not a stronger denoiser.
- Light paths: set `max_bounces` and per-type bounces (diffuse, glossy, transmission, volume) to the minimum that looks right; transparent bounces must cover stacked alpha leaves or foliage turns black.
- Clamps: `sample_clamp_indirect` (and rarely direct) kill fireflies but darken bright indirect light; set once from a test frame.
- `filter_glossy` blurs sharp caustic paths; disable reflective/refractive caustics unless the shot needs them. Why: they are the main firefly source.
- Many lights: keep the light tree on; tiny bright emitters are firefly sources, so give them size or replace them with real lights.
- Volumes: cost scales with step rate and bounces; prefer homogeneous density where possible, raise `volume_step_rate` until slicing disappears, keep volume bounces at 0–1.

## Time budget
- Before committing, render one representative final frame at final resolution and settings; record seconds per frame.
- Budget = seconds per frame × frame count × (1 + retake margin). Show the number to the owner with the GO request.
- If over budget: lower the adaptive threshold only where needed (light groups, holdouts, per-object visibility), reduce bounces, bake heavy effects, before cutting resolution.

## GPU and memory
- Use the GPU backend (OptiX/CUDA/HIP/Metal); keep `use_persistent_data` on for animations to skip re-sync per frame.
- Out of memory: enable tiling (`use_auto_tile`, smaller `tile_size`), simplify textures (`texture_limit`), instance repeated geometry.
- One Blender render at a time per GPU; no live rendered viewport during final renders.

## Output and determinism
- Render 16-bit PNG or EXR (multilayer when grading or compositing); encode delivery with dither.
- Fix `seed`; decide `use_animated_seed` in the motion test (off = static noise pattern, on = per-frame noise) and keep it.
- Same Blender version, device type and settings for every frame of a shot. Why: CPU/GPU or version changes alter noise and break frame reuse at the seam.

## Test protocol
1. Pick 3–5 fixed frames covering deep shadow, dense volume, foliage, glass/specular and the brightest light.
2. Render fixed crops; measure noise (std-dev on a flat region), firefly count and seconds per frame.
3. Ablate one setting at a time (threshold, bounces, clamp, caustics, volume step rate); keep the cheapest that meets the target.
4. Render a ~2 s motion test with the denoiser on; diff consecutive frames for blotch crawl and flicker.
5. Present budget + labelled before/after vs the approved original; full render only on owner GO.

## Known traps
- Judging a denoised still: hides noise that crawls in motion.
- Raising the clamp to fix fireflies globally: dulls all bright bounce light; find the emitter or caustic path instead.
- Too few transparent bounces: black leaves and hair.
- Uncapped volume steps in large domains: render time explodes; tighten the domain to the visible region.
- Mixing devices or Blender versions across a shot: visible seam where frames meet.
