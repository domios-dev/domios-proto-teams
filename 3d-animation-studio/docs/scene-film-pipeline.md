# Scene film pipeline for Unreal and Blender

For picture-led films, review the canonical moving cut silently at normal speed. Verify that Play and the visible timeline show the same revision and full range. Duration approval alone leaves music, ambience, effects and mixing on hold. Wait for the owner's PICTURE LOCK on the moving edit. Reopen picture review if pacing changes. Respect an explicit music-led or dialogue brief.

Start with `docs/blockout-first.md`. The Producer owns the story, composition, pace and assessment of each iteration. Respect owner feedback, established camera references and any delegated decisions.

## 1. Brief and visual intent

Record what the audience should understand in each shot, what can change and which views or objects must stay fixed. Identify the working engine and known delivery budget. Use reference images to clarify the large forms.

## 2. Blockout and camera review

1. In one working level or scene, assemble the whole action from simple reversible volumes. Keep existing accepted geometry. Use one writer for coupled visible changes and preserve the owner's manual edits.
2. Block camera positions, lenses, scale, timing, supports, physical consequences and cuts. Test a rough foreground, a clear subject and layered distance. Compare light and mist as broad values.
3. Inspect the same key frames at thumbnail size, watch the affected passage at normal speed, then step across the joins. Show the owner the change early. Fix failed shapes in place and repeat the affected check.
4. Record the approved composition and what to preserve. When the shot still fails, stay in blockout. No asset orders, final bakes or finish work yet.

## 3. Isolated assets after shape approval

- Build and verify each finished replacement in isolation before it enters the live scene. Rough proxies are already in the scene. Why: defects are cheap to see alone and expensive to find in a dense set.
- Isolated QC = turnaround render on neutral grey + wireframe + scale check against a human-size reference; critic PASS required.
- Prefer procedural assets in code (bmesh / Geometry Nodes, seeded). Why: re-runnable, tunable and deterministic.
- Generated meshes (image-to-3D) need cleanup before use: strip loose islands and skirts, fix normals, decimate, re-QC. Retire an asset when cleanup costs more than building it.
- Keep an asset manifest (path, source, status, owner); the delivery scene uses only approved assets.

## 4. Set dressing — one live master scene
- Use one current working scene or map in the chosen engine. In Blender keep one master `.blend`; every object/material/collection has one named owner slice. Edit only your slice; message the owner for anything else. Why: parallel edits without ownership overwrite each other.
- Keep repeatable changes in Studio operations or scoped build modules with exact before and after evidence and a rollback path.
- Small steps: one focused change per call; save right after it completes, never mid-edit.
- Instance repeated assets (shared mesh data) and vary transform/shading per instance. Why: memory and believable variety.
- Keep intentional negative space. Dress only gaps that weaken the story or reveal an unfinished edge.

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
- Bake all sims, wind, cloth, particles and caches to disk with relative paths before final delivery where applicable. Why: deterministic frames and no per-render resimulation.

## 7. Confirm the delivery route already established at kickoff
| Owner wants | Branch | Skill |
|---|---|---|
| Connected Unreal project | Editor playback, then approved Sequencer job | 3D Studio Spinal Operate |
| Fast iteration, many looks, real-time preview | EEVEE Next (rasterised) | `skills/render-realtime-eevee` |
| Maximum fidelity (GI, caustics, true volumes) | Cycles path tracing | `skills/render-offline-cycles` |
| Stylised neural look from clay | Clip Lab neural line | `skills/h3-clay-pipeline` |
- Record the branch and the per-frame time budget in the brief; switching branches later re-opens look-dev.

## 8. Evidence ladder before cost
Use these checks for production finishing. During blockout use only the quick checks from section 2. Honor the agreed owner checkpoints.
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
