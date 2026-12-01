# Clip Lab Shared Scene Kit (`clip-lab/lib/`)

Reusable Blender 4.5.9 helpers extracted from first-round passing Clip Lab scenes. Designed so every new scene passes all 6 `lab_lint.py` checks **by construction**.

## Files
- [`scene_kit.py`](./scene_kit.py) — core Blender 4.5.9 library (stdlib + `bpy`/`mathutils` only; zero external installs).
- [`build_template.py`](./build_template.py) — complete working reference script (`--preview` / `--full` / `--out`).

## 15-Line Quick Start

```python
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "lib"))
import scene_kit as sk

scene = sk.init_scene(frames=243, fps=24)
grid  = sk.beat_grid(bpm=122.0, drop_frame=94, track="music/<track>.mp3",
                     drop_s=33.2, out_path=out_dir / "beat_grid.json")
set_objs = sk.enclosed_set(mode="room", size=(12, 10, 6.5))          # 0.0% depth voids
hero     = sk.make_empty("HeroRoot")                                 # BIG & FEW solid rig
sk.make_box("HeroBody", size=(0.9, 0.7, 0.8), loc=(0, 0, 0.4), parent=hero)
# ... animate hero using sk.ballistic(), sk.squash_stretch(), sk.clamp_above_floor() ...
cam  = sk.create_camera(scene, lens=36.0)
info = sk.cam_path(cam, cam_knots, hero_targets, bar_frames=[1, 47, 94, 142, 243], target_smooth_sigma=7.0)
d_min, d_max = sk.auto_depth_range(info["positions"], set_objects=set_objs, hero_center=(0, 0, 0.5))
sk.setup_clay_depth(scene, out_dir, d_min, d_max)
sk.audit_scene(scene, cam, hero_root=hero)
sk.render_scene(scene, out_dir, preview=args.preview)
```

## Function Reference

| Category | Helpers | What `lab_lint.py` Error It Prevents |
|---|---|---|
| **Setup & Render** | `init_scene`, `setup_clay_depth`, `render_scene` | Wrong render engine, missing 16-bit Z pass, bad depth polarity |
| **Beat Grid** | `beat_grid`, `beat_pulse` | Off-beat drops, mismatched music timing (`beat_grid.json` auto-saved) |
| **Camera** | `create_camera`, `aim_camera`, `cam_path` | Velocity spikes, near-zero stops, camera cuts, jerky aim on jumps |
| **Safe Rotation** | `safe_heading`, `yaw_from_velocity`, `safe_spin_angle` | `>45 deg/frame` `heading_flips` (unwraps `atan2` & caps spin RPM) |
| **Physics** | `ballistic`, `ballistic_apex`, `floor_slide`, `squash_stretch`, `spring_follow`, `rock_lift`, `cylinder_tilt_lift`, `clamp_above_floor` | Floor clipping on tumble/landing, floaty arcs, stiff motion |
| **Set & Geometry** | `make_empty`, `make_box`, `make_cyl`, `make_sphere`, `enclosed_set`, `auto_depth_range` | `thin_meshes` (`>=2.2 cm` enforced), black depth voids (`0.0%`) |
| **Pre-Render QA** | `audit_scene` | Catches clearance `<0.45 m`, wall pass-through, crops, flips in 1 sec |

---

## Mandatory Pre-Build BEAT SHEET Template (Paste into `ideas/<idea>/README.md`)

Get quick critic sign-off on this table **BEFORE** opening Blender:

```markdown
## Beat Sheet — `<idea>` (`<author>`, `<platform>`, Age `<Xh>`)
- **Track:** `music/<file>.mp3` (`<BPM> BPM`, Drop @ `<drop_s>s` -> `--beat <drop_frame>`, `start_s = <start_s>`)
- **BIG & FEW Cast (`<= 5` moving assemblies, all `>= 40 px`):** 1. `<Hero>` ...
- **Enclosed Set:** `<room / dome description matching author photo>`

| Bar | Frames | Action / Physics | Camera Move & Lens |
|---|---|---|---|
| 1 | `f1..47` | Exact `f1` source-photo match; hero wakes on beat | Slow establishing push-in (`36 mm`) |
| 2 | `f48..93` | Anticipation / coil / wind-up | Confident orbit to side 3/4 (`32 mm`) |
| 3 (DROP) | `f94..140` | Earned hero payoff on exact drop beat (`G=9.81` / contact physics) | Low hero tracking arc (`26–30 mm`) |
| 4 | `f141..188` | Follow-through / reaction / comedic settle | Tight hero close-up (`46–52 mm`) |
| 5 | `f189..243` | Victory groove / clean hero end pose | Smooth pull-back settle (`34 mm`) |
```
