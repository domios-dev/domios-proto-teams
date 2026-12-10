# Scene Film Pipeline (`v0.5.0` — Full 3D Scene Films in Blender)

The third production line, next to episodes and Clip Lab: one continuous rendered 3D scene film (environment, atmosphere, camera move, sound), built in Blender and rendered on the branch the owner picks. Each stage ends at an owner gate; nothing moves on without it.

## Line at a glance
`brief + look refs -> layout & camera -> assets -> set dressing -> look-dev & lighting -> atmosphere & FX -> render-branch choice -> evidence ladder -> critic full sweep -> finishing -> archive`

## 1. Brief and look refs — `orchestrator`, `art_director`
- Write the owner's requirements as a numbered checklist with acceptance criteria; never drop or reinterpret an item silently. Why: the checklist is what every later gate is judged against.
- Collect 3–6 look refs (mood, palette, time of day, lens) and get owner OK before any modelling. Why: look drift is the costliest rework.
- Ask the render-branch question here (see section 7) so assets and budgets fit the branch from day one.

## 2. Layout, blocking and camera — `env_artist`, `animator`
- Block the set with grey primitives and lock the camera path and timing first. Why: framing decides which assets need detail.
- Owner approves a grey blocking flythrough (low-res viewport or Workbench) before assets start.
- Keep camera clearance from geometry on every frame; ease velocity in and out (no abrupt braking). Why: clipping and jerks read instantly at full resolution.

## 3. Assets — `modeler_3d` (asset-first)
- Build and verify every prop/tree/structure in isolation before it enters the scene. Why: defects are cheap to see alone and expensive to find in a dense set.
- Isolated QC = turnaround render on neutral grey + wireframe + scale check against a human-size reference; critic PASS required.
- Prefer procedural assets in code (bmesh / Geometry Nodes, seeded). Why: re-runnable, tunable and deterministic.
- Generated meshes (image-to-3D) need cleanup before use: strip loose islands and skirts, fix normals, decimate, re-QC. Retire an asset when cleanup costs more than building it.
- Keep an asset manifest (path, source, status, owner); the scene uses only manifested, PASSed assets.

## 4. Set dressing — one live master scene
- Exactly one master `.blend`; every object/material/collection has one named owner slice. Edit only your slice; message the owner for anything else. Why: parallel edits without ownership overwrite each other.
- Every change lives in an idempotent build module (`modules/build_<slice>.py`) that can be re-run from scratch or rolled back. Why: ad-hoc GUI edits are unreviewable and lost on crash.
- Small steps: one focused change per call; save right after it completes, never mid-edit.
- Instance repeated assets (shared mesh data) and vary transform/shading per instance. Why: memory and believable variety.
- Leave no empty voids in frame: dress foreground and edges along the camera path.

## 5. Look-dev and lighting — `env_artist`
- Set one exposure for the film; change brightness with exposure/view transform, not by pushing key lights. Why: hot keys flatten atmosphere and blow highlights.
- Motivated lighting only (sun/moon/sky + practicals); check every light for hotspots on nearby surfaces.
- Materials: plausible roughness/specular, no plastic sheen; foliage uses alpha cutouts and thin translucency.
- Look-dev stills at fixed camera frames, compared labelled against the approved look ref.

## 6. Atmosphere and FX — `fx_artist`
- Every volume fades smoothly to zero density at its bounds (gradient or noise mask). Why: hard boxes show as walls and slices.
- Global haze is a grade (mist pass / compositor depth fog), not one huge dense volume. Why: cheaper, controllable, no stepping.
- Check volumetric shadows and light shafts on and off; keep the one that reads.
- Particles near the camera fade alpha by camera distance and cap emission/size. Why: near-lens particles blow out into streaks.
- Bake all sims, wind, cloth, particles and caches to disk with relative paths before any test render. Why: deterministic frames and no per-render resimulation.

## 7. Render-branch choice (asked at kickoff, owner decides)
| Owner wants | Branch | Skill |
|---|---|---|
| Fast iteration, many looks, real-time preview | EEVEE Next (rasterised) | `skills/render-realtime-eevee` |
| Maximum fidelity (GI, caustics, true volumes) | Cycles path tracing | `skills/render-offline-cycles` |
| Stylised neural look from clay | Clip Lab neural line | `skills/h3-clay-pipeline` |
- Record the branch and the per-frame time budget in the brief; switching branches later re-opens look-dev.

## 8. Evidence ladder before cost
Climb one rung at a time; the owner says GO at each rung.
1. Single stills at key frames (preview resolution).
2. Close-up crops of risky areas (thin geometry, volumes, foliage, highlights).
3. Labelled before/after vs the approved original (same frame, same crop, slider when possible).
4. Short motion test (~2 s) at final settings to see flicker, noise crawl and sim motion.
5. Full render only after explicit owner GO. Why: full renders burn hours and lock the GPU.
- Diagnose defects by measured ablation: fix a crop, toggle ONE factor, measure a metric (noise/grain std-dev, frame-to-frame delta). Never ship a fix on a hypothesis. Why: plausible causes are often wrong.

## 9. Critic full sweep — `critic` / `qa_critic`
- Inspect the whole frame across the whole timeline, not one crop or one frame.
- Repeat at boosted exposure/contrast to expose noise, banding, fireflies, slices and holes in dark areas.
- Temporal check: frame-to-frame difference and real-speed playback for flicker, popping and crawling noise.
- Verify every owner checklist item and every asset in the manifest; report frame ranges and the owner slice for each defect.

## 10. Finishing — `videographer`, `sound_director`
- Render 16-bit frames (PNG/EXR); encode delivery with dither to 8/10-bit. Why: avoids banding in gradients and haze.
- Soundtrack and stems via Domios Audio Studio; edit and mux in Domios Video Studio.
- Edit-layer media is encoded all-intra (every frame a keyframe). Why: the live editor preview stays frame-exact.
- Cut vertical 9:16 from the same 16-bit masters (reframe, not re-render) unless the owner asks for a new camera.
- Only the single final deliverable goes to the owner's visible location; tests and intermediates stay in the project. Why: clutter hides the real file.

## 11. Frame reuse and determinism
- With baked caches, fixed seeds and unchanged scene, renders are deterministic: frames from an approved test run can be kept and only the rest rendered.
- Verify the join: diff the seam frame (and one neighbour) between runs before splicing.

## 12. Archive
- Prune intermediates; keep sources, build modules, caches, masters, final deliverables and the owner checklist.
- Relink every path relative, reopen the archive copy and verify bakes and textures resolve (no missing files).
