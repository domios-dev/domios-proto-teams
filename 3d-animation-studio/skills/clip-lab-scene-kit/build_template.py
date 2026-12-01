"""Canonical Clip Lab Scene Template using clip-lab/lib/scene_kit.py.

Usage:
  blender --background --python build_template.py -- --preview --out /tmp/kit_smoke
  blender --background --python build_template.py -- --full --out /tmp/kit_smoke
"""
from __future__ import annotations

import argparse
import math
import pathlib
import sys

# Ensure clip-lab/lib is importable whether called from ideas/<idea>/build.py or lib/
_THIS = pathlib.Path(__file__).resolve()
for _cand in (_THIS.parent, _THIS.parents[1] / "lib", _THIS.parents[2] / "lib"):
    if (_cand / "scene_kit.py").is_file() and str(_cand) not in sys.path:
        sys.path.insert(0, str(_cand))
        break

import bpy
from mathutils import Vector

import scene_kit as sk

FRAMES = 243
FPS = 24
BPM = 129.0
DROP_FRAME = 90
TRACK = "music/<track>.mp3"
DROP_S = 75.7


def parse_args() -> argparse.Namespace:
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    ap = argparse.ArgumentParser(description="Clip Lab Scene Template")
    ap.add_argument("--out", required=True, help="Output version folder (e.g. v001)")
    ap.add_argument("--preview", action="store_true", help="Render sparse 12-beat preview")
    ap.add_argument("--full", action="store_true", help="Render full 243 frames")
    return ap.parse_args(argv)


def build_hero() -> tuple[bpy.types.Object, bpy.types.Object, bpy.types.Object]:
    """Build a chunky, BIG & FEW hero assembly (zero thin meshes)."""
    root = sk.make_empty("HeroRoot", loc=(0.0, 0.0, 0.0))
    body = sk.make_box("HeroBody", size=(0.90, 0.72, 0.76), loc=(0.0, 0.0, 0.38), parent=root, bevel=0.04)
    sk.make_cyl("HeroDial", radius=0.22, depth=0.14, loc=(0.0, -0.36, 0.44), rot=(math.pi * 0.5, 0.0, 0.0), parent=root)
    antenna = sk.make_empty("HeroAntennaPivot", loc=(0.24, 0.0, 0.76), parent=root)
    sk.make_cyl("HeroAntennaRod", radius=0.032, depth=0.46, loc=(0.0, 0.0, 0.23), parent=antenna)
    sk.make_sphere("HeroAntennaTip", radius=0.075, loc=(0.0, 0.0, 0.48), parent=antenna)
    return root, body, antenna


def main() -> None:
    args = parse_args()
    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    scene = sk.init_scene(frames=FRAMES, fps=FPS)
    grid = sk.beat_grid(
        bpm=BPM,
        drop_frame=DROP_FRAME,
        frames=FRAMES,
        fps=FPS,
        track=TRACK,
        drop_s=DROP_S,
        out_path=out_dir / "beat_grid.json",
    )
    fpb = grid["frames_per_beat"]

    # 1. Enclosed room set + grounded background props (0.0% black depth voids)
    set_objs = sk.enclosed_set(mode="room", size=(14.0, 12.0, 6.5), center=(0.0, 0.0, 0.0), floor_z=0.0)
    sk.make_box("SetBench", size=(3.8, 1.1, 0.85), loc=(-1.6, 3.4, 0.425), apply_loc=True, bevel=0.025)
    sk.make_box("SetCrate", size=(0.95, 0.95, 0.75), loc=(2.4, 2.8, 0.375), rot=(0.0, 0.0, 0.22), apply_loc=True)

    # 2. Hero rig + beat-locked physics (bounce -> squat -> G=9.81 drop hop -> skid + spring antenna)
    hero, _body, antenna = build_hero()
    p_start = Vector((0.0, 0.0, 0.0))
    p_land = Vector((1.15, -0.35, 0.0))
    f_land = 122

    # Precompute lateral impulse for damped 2nd-order antenna spring follow-through
    accel_impulses = []
    for f in range(1, FRAMES + 1):
        imp = 0.0
        if DROP_FRAME - 2 <= f <= DROP_FRAME + 3:
            imp = -38.0
        elif f_land - 1 <= f <= f_land + 3:
            imp = 52.0
        accel_impulses.append(imp)
    ant_angles = sk.spring_follow(accel_impulses, k=110.0, c=5.8, fps=FPS)

    # Compute smooth trajectory & unwrapped yaw
    raw_positions: list[Vector] = []
    raw_yaws: list[float] = []
    for f in range(1, FRAMES + 1):
        if f < DROP_FRAME:
            pos = p_start.copy()
            yaw = 0.0
        elif f <= f_land:
            pos = sk.ballistic(p_start, p_land, f, DROP_FRAME, f_land, g=9.81, fps=FPS)
            u = (f - DROP_FRAME) / float(f_land - DROP_FRAME)
            yaw = 0.35 * math.sin(math.pi * u)
        else:
            dt = (f - f_land) / float(FPS)
            pos = sk.floor_slide(p_land, dir_xy=(0.92, -0.38), dist=0.42, dt_sec=dt, mu=3.4)
            yaw = 0.14 * math.exp(-3.0 * dt)
        raw_positions.append(pos)
        raw_yaws.append(yaw)

    yaws = sk.safe_heading(raw_yaws, max_step_deg=35.0)
    hero_aim_targets: list[Vector] = []

    for idx, f in enumerate(range(1, FRAMES + 1)):
        scene.frame_set(f)
        pos = raw_positions[idx].copy()
        pulse = sk.beat_pulse(f, DROP_FRAME, fpb)

        # Squash/stretch + anticipation squat + landing recovery
        sz = 1.0 - 0.08 * pulse
        roll = 0.0
        if 74 <= f < DROP_FRAME:
            u = sk.ss((f - 74.0) / float(DROP_FRAME - 74))
            sz = 1.0 - 0.22 * u
        elif DROP_FRAME <= f <= f_land:
            u = (f - DROP_FRAME) / float(f_land - DROP_FRAME)
            sz = 1.0 + 0.18 * math.sin(math.pi * u)
            roll = 0.18 * math.sin(2.0 * math.pi * u)
        elif f_land < f <= f_land + 14:
            u = (f - f_land) / 14.0
            sz = 1.0 - 0.24 * math.exp(-4.0 * u) * math.cos(2.0 * math.pi * u)

        hero.scale = sk.squash_stretch(sz)
        hero.rotation_euler = (0.0, roll, yaws[idx])
        hero.location = pos
        if f < DROP_FRAME or f >= f_land:
            # Keep feet strictly flush on floor even while rocking/squashing
            sk.clamp_above_floor(hero, z_floor=0.004, seat_flush=True)
        else:
            sk.clamp_above_floor(hero, z_floor=0.004, seat_flush=False)

        hero.keyframe_insert("location", frame=f)
        hero.keyframe_insert("rotation_euler", frame=f)
        hero.keyframe_insert("scale", frame=f)

        antenna.rotation_euler = (0.0, sk.clamp(ant_angles[idx], -0.65, 0.65), 0.0)
        antenna.keyframe_insert("rotation_euler", frame=f)
        hero_aim_targets.append(hero.location + Vector((0.0, 0.0, 0.48)))

    # 3. Single continuous C1 Catmull-Rom camera aligned to bar boundaries
    cam = sk.create_camera(scene, lens=36.0)
    cam_knots = [
        Vector((0.0, -3.5, 1.35)),
        Vector((-1.55, -3.1, 1.15)),
        Vector((0.35, -3.85, 1.65)),
        Vector((2.75, -3.35, 1.30)),
        Vector((1.75, -4.15, 1.52)),
    ]
    bar_kn = [1, 47, DROP_FRAME, 142, FRAMES]
    cam_info = sk.cam_path(
        cam,
        knots=cam_knots,
        targets=hero_aim_targets,
        bar_frames=bar_kn,
        lens_knots=[36.0, 34.0, 28.0, 42.0, 34.0],
        frames=FRAMES,
        ease_amp=0.14,
        target_smooth_sigma=7.0,
    )

    # 4. Auto depth range + Workbench clay & 16-bit Z-depth compositor
    d_min, d_max = sk.auto_depth_range(cam_info["positions"], set_objects=set_objs, hero_center=p_start)
    sk.setup_clay_depth(scene, out_dir, depth_min=d_min, depth_max=d_max)
    print(f"DEPTH_RANGE min={d_min} max={d_max} cam_step={cam_info['min_step']}..{cam_info['max_step']}")

    # 5. Fast in-Blender pre-render audit (mirrors lab_lint.py!)
    sk.audit_scene(scene, cam, hero_root=hero, sample_step=3)

    # 6. Save scene.blend + render preview or full animation
    sk.render_scene(scene, out_dir, preview=bool(args.preview and not args.full))


if __name__ == "__main__":
    main()
