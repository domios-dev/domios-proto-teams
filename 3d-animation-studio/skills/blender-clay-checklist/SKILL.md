---
name: blender-clay-checklist
description: Current Blender Workbench Clay Gate checklist — beat sheet first (2-min critic), scene_kit.py, big/few/thick (>=40 px, <=5 moving assemblies, >=2-3 cm thick), and all 10 pre-gate lab_lint checks (camera inside/through geo, heading flips, static cam/hero, depth voids, hero crops, tiny moving objects, thin meshes, missing music, keyframe off-by-one).
---

# Blender Clay Gate Checklist (`v0.4.0`)

Before building, write the per-bar beat sheet in `ideas/<idea>/README.md` and get a **~2-minute Critic approval**. Build with `skills/clip-lab-scene-kit/scene_kit.py` so every scene passes all pre-gate `lab_lint.py` checks **by construction**.

Run before every Clay Gate submission (must pass with **0 errors**):
```text
python <workspace>/lab_lint.py <idea>/job.json --export <idea>/vNNN --scene <idea>/vNNN/scene.blend
```
Add `--render <raw-run>/native.mp4` before finalizing a raw render.

## Big, Few, Thick & Fast Workbench Clay
- **Big, few, thick:** Action objects must be at least **6% of frame height (`>= 40 px` at `512×640`)** while moving, with **at most ~5 key moving assemblies** at once. Zero paper-thin planes: every mesh is **>= 2–3 cm thick** with bevels (`scene_kit.py` enforces `>= 2.2 cm`). Fine surface detail comes from keyframes and the prompt, never tiny clay swarms.
- **Schematic clay is OK:** Clay carries readable silhouette, blocked enclosed set (never a void), believable motion, WOW, and camera. Critics never reject clay on geometry polish (1 fix round, at most 2, then escalate).
- **Fast Workbench clay only:** `BLENDER_WORKBENCH`, flat neutral matte, shadows **off**, cavity/AO **off**, `512×640`, `243` frames (`10.125 s` @ `24 fps`), plus same-camera 16-bit clamped Z depth (`sk.auto_depth_range` -> near = white / far = black). **Never use Cycles for clay.** Strip source lights and exclude VFX/volume helpers.

## All 10 Mandatory Pre-Gate `lab_lint.py` Checks

| Check | Threshold / Failure Condition | Prevention via `scene_kit.py` |
|---|---|---|
| **1. Camera inside geometry (`cam_inside_geo`)** | Camera enters any mesh or `min_clearance < 0.45 m` (`>= 0.60 m` target near walls/portals) | `sk.audit_scene` BVH clearance check before rendering |
| **2. Camera through geometry (`cam_through_geo`)** | Camera segment ray-casts through a wall, floor, or prop between consecutive frames | `sk.audit_scene` segment ray-cast + `sk.cam_path` |
| **3. Heading flips (`heading_flips`)** | Any object rotation step `> 45 deg/frame` (`atan2` wrap or excessive spin RPM) | `sk.safe_heading`, `sk.yaw_from_velocity`, `sk.safe_spin_angle` |
| **4. Static camera or hero (`max_static_cam_run`, `max_static_hero_run`)** | Dead camera stops (`>= 3` consecutive steps `< 0.002 m`) or unchanged dead tail (`> 12` frames) | `sk.cam_path` (`ease_amp` in `0.0..0.25`, strictly positive speed) |
| **5. Depth voids (`0.0%` black slits)** | Interior black depth pixels `> 4 px`, flat/inverted depth polarity, or out-of-range clamp | `sk.enclosed_set(mode="room" \| "dome")` + `sk.auto_depth_range` |
| **6. Hero crops (`hero_crop_frames`)** | Hero mesh bounds clip frame edges (`< 3%` margin) outside an approved close-up | `sk.audit_scene(scene, cam, hero_root=hero)` projection check |
| **7. Tiny moving objects (`tiny_moving_meshes`)** | Moving action objects smaller than **40 px** (`~6%` of `640 px` height) — turn into H3 mush | BIG & FEW design (`<= 5` moving assemblies, all `>= 40 px`) |
| **8. Thin meshes (`thin_meshes`)** | Any mesh thinner than **2 cm** (`scene_kit` enforces `>= 2.2 cm`) | `sk.make_box`, `sk.make_cyl`, `sk.make_sphere` auto-clamp |
| **9. Missing music file (`beat_grid`)** | Referenced choreographed track missing from `<workspace>/music/` or mismatched drop timing | `sk.beat_grid(..., track=...)` validates track file on disk & writes `beat_grid.json` |
| **10. Keyframe off-by-one (`kf-f(N-1)`)** | `kf-fNNN.png` does not match 1-based `clay/{NNN+1:04d}.png` better than its `±1` neighbors | Name keyframe strictly `kf-f(N-1).png` for `clay/N.png` (`clay/0001.png -> kf-f000.png`) |

## Additional Physics & Continuity Checks (Checked FIRST by Critic)
- **Grounding & attachments:** `abs(part_bottom_z - support_top_z) <= 0.01 m` (`sk.clamp_above_floor`); connected attachments `<= 0.02 m`; wheel spin matches travel vector (`dot(cross(w, r), t) > 0`).
- **Zero `hide_render` pop-in keys:** Never keyframe render visibility; keep helpers in excluded collections.
- **Confident bar-paced camera:** One smooth eased move per bar along ONE continuous Catmull–Rom path, zero wobble or drift, active motion across the `1–2 s` clay reveal window.
- **Raw opening colour (`f0–f20`):** `lab_lint.py --render` requires mean HSV saturation `>= 0.045` before finishing.
