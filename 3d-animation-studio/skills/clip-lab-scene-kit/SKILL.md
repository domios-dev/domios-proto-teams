---
name: clip-lab-scene-kit
description: Reusable Blender 4.5+ Scene Kit (scene_kit.py, build_template.py, README.md, beat-sheet-template.md) so every Clip Lab build passes all pre-gate lab_lint checks by construction — beat grid, occlusion-safe Catmull-Rom camera, safe unwrapped headings, Newtonian physics, enclosed sets with auto depth range, thick >=2.2 cm solids, and 2-minute pre-build beat sheet.
---

# Clip Lab Scene Kit (`scene_kit.py` + Beat Sheet)

Use this skill for **every** Clip Lab Blender build so scenes pass Clay Gate on the first round by construction.

## Bundled Files
- `scene_kit.py` — stdlib + `bpy`/`mathutils` Blender 4.5+ library (zero external installs).
- `build_template.py` — complete runnable reference script (`--preview` / `--full` / `--out`).
- `README.md` — 15-line quick start, helper table, and embedded beat-sheet guide.
- `beat-sheet-template.md` — copy-ready mandatory pre-build beat sheet.

## Mandatory Pre-Build Workflow
1. **Beat Sheet First (~2-Minute Critic Approval):** Paste `beat-sheet-template.md` into `ideas/<idea>/README.md` BEFORE opening Blender (frames, hero action, physics, camera shot size/angle/lens/move, music moment, enclosed set list, BIG & FEW cast `<= 5` moving assemblies `>= 40 px`). Get fast `critic` approval (~2 min) before coding `build.py`.
2. **Build with `scene_kit.py`:**
   - `sk.init_scene(frames=243, fps=24)` — configures `BLENDER_WORKBENCH` flat neutral matte clay (`512×640`, shadows/AO off).
   - `sk.beat_grid(bpm=..., drop_frame=..., track="music/<track>.mp3", drop_s=..., out_path=out_dir / "beat_grid.json")` — validates the music file exists on disk and saves the frame-locked beat grid.
   - `sk.enclosed_set(mode="room" | "dome", ...)` + `sk.auto_depth_range(...)` — guarantees `0.0%` black depth voids and calibrated 16-bit Z polarity.
   - `sk.make_box` / `sk.make_cyl` / `sk.make_sphere` — enforces `>= 2.2 cm` solid thickness (`MIN_SOLID_THICKNESS_M = 0.022`, preventing `thin_meshes`).
   - `sk.ballistic`, `sk.floor_slide`, `sk.squash_stretch`, `sk.spring_follow`, `sk.rock_lift`, `sk.clamp_above_floor` — real grounded physics with zero floor clipping.
   - `sk.safe_heading`, `sk.yaw_from_velocity`, `sk.safe_spin_angle` — unwraps `atan2` and caps spins safely below `45 deg/frame` (`heading_flips`).
   - `sk.cam_path(...)` — single continuous C1 bar-eased Catmull–Rom camera (one move per bar, zero wobble, zero near-zero stops, smooth target tracking).
   - `sk.audit_scene(scene, cam, hero_root=hero)` — fast 1-second in-Blender check catching clearance `< 0.45 m`, wall pass-through, thin meshes, heading flips, hero crops, and tiny heroes before rendering.
3. **Run Pre-Gate Lint (`0` Errors Required):** Export `--preview` first to check framing, then `--full` (243 frames), and pass `python <workspace>/lab_lint.py <idea>/job.json --export <idea>/vNNN --scene <idea>/vNNN/scene.blend` with **0 errors** before submitting to `critic` Clay Gate.
