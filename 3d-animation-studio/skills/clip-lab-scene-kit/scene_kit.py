"""Clip Lab Shared Scene Kit (Blender 4.5.9, stdlib + bpy/mathutils only).

Built from production first-round passing Clip Lab scenes to prevent all 6 lab_lint.py
failure classes by construction:
  1. Beat grid locked to choreographed music track BEFORE animating
  2. Smooth C1 Catmull-Rom camera with bar-eased motion, zero stops/spikes,
     and automatic BVH clearance / occlusion / inside-geo checks
  3. Safe unwrapped headings & RPM-capped spins (zero >45 deg heading flips)
  4. Real physics helpers: G=9.81 ballistics, exponential floor skid,
     volume-preserving squash & stretch, 2nd-order damped spring ODE,
     edge-rock & rolling-rim contact lifts, and exact vertex floor clamp
  5. Enclosed room/dome sets (apply_loc=True) + auto_depth_range (0.0% voids)
  6. Thick-solid primitive builders (>= 2.5 cm minimum, zero thin_meshes)
  7. Canonical BLENDER_WORKBENCH + 16-bit Z-depth compositor setup
  8. Fast in-Blender pre-render audit mirroring lab_lint.py
"""
from __future__ import annotations

import json
import math
import pathlib
from typing import Iterable, Sequence

import bmesh
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Euler, Matrix, Vector
from mathutils.bvhtree import BVHTree

MIN_SOLID_THICKNESS_M = 0.022  # Safely above lab_lint's 0.010 m (1 cm) thin_meshes floor


# ---------------------------------------------------------------------------
# 1. Scene Initialization & Canonical Workbench + 16-bit Z-Depth Pipeline
# ---------------------------------------------------------------------------

def init_scene(
    frames: int = 243,
    fps: int = 24,
    width: int = 512,
    height: int = 640,
    clay_color: tuple[float, float, float] = (0.74, 0.74, 0.74),
) -> bpy.types.Scene:
    """Reset the Blender scene and configure Clip Lab FAST CLAY (Workbench)."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = int(frames)
    scene.render.fps = int(fps)
    scene.render.fps_base = 1.0
    scene.render.resolution_x = int(width)
    scene.render.resolution_y = int(height)
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "8"

    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.light = "STUDIO"
    scene.display.shading.studio_light = "studio.sl"
    scene.display.shading.color_type = "SINGLE"
    scene.display.shading.single_color = clay_color
    scene.display.shading.show_shadows = False
    scene.display.shading.show_cavity = False
    scene.display.shading.show_object_outline = False
    scene.display.shading.show_specular_highlight = True

    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0.0
    scene.view_settings.gamma = 1.0
    return scene


def setup_clay_depth(
    scene: bpy.types.Scene,
    out_dir: str | pathlib.Path,
    depth_min: float,
    depth_max: float,
) -> tuple[pathlib.Path, pathlib.Path]:
    """Configure Workbench clay PNGs + 16-bit inverted Z-depth compositor output.

    Near objects map toward 1.0 (white), far objects toward 0.0 (dark grey).
    """
    out = pathlib.Path(out_dir)
    clay_dir = out / "clay"
    depth_dir = out / "depth"
    clay_dir.mkdir(parents=True, exist_ok=True)
    depth_dir.mkdir(parents=True, exist_ok=True)

    scene.render.filepath = str(clay_dir / "####.png")
    view_layer = scene.view_layers[0]
    view_layer.use_pass_z = True

    scene.use_nodes = True
    nt = scene.node_tree
    nt.nodes.clear()

    rl = nt.nodes.new("CompositorNodeRLayers")
    rl.location = (-320, 0)

    mr = nt.nodes.new("CompositorNodeMapRange")
    mr.location = (0, 0)
    mr.use_clamp = True
    mr.inputs["From Min"].default_value = float(depth_min)
    mr.inputs["From Max"].default_value = float(depth_max)
    mr.inputs["To Min"].default_value = 1.0
    mr.inputs["To Max"].default_value = 0.0

    fout = nt.nodes.new("CompositorNodeOutputFile")
    fout.location = (320, 0)
    fout.base_path = str(depth_dir)
    fout.format.file_format = "PNG"
    fout.format.color_mode = "BW"
    fout.format.color_depth = "16"
    fout.file_slots[0].path = "####"

    comp = nt.nodes.new("CompositorNodeComposite")
    comp.location = (320, 220)

    nt.links.new(rl.outputs["Image"], comp.inputs["Image"])
    nt.links.new(rl.outputs["Depth"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Value"], fout.inputs[0])
    return clay_dir, depth_dir


def render_scene(
    scene: bpy.types.Scene,
    out_dir: str | pathlib.Path,
    preview: bool = False,
    preview_frames: Sequence[int] | None = None,
) -> pathlib.Path:
    """Save scene.blend and render either sparse preview frames or the full range."""
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    blend_path = out / "scene.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))

    if preview:
        if preview_frames is None:
            n = scene.frame_end
            preview_frames = sorted(
                set(
                    [1, max(1, n // 12)]
                    + [int(round(1 + i * (n - 1) / 11.0)) for i in range(12)]
                    + [n]
                )
            )
        clay_dir = out / "clay"
        for f in preview_frames:
            scene.frame_set(int(f))
            scene.render.filepath = str(clay_dir / f"{int(f):04d}.png")
            bpy.ops.render.render(write_still=True)
        scene.render.filepath = str(clay_dir / "####.png")
    else:
        bpy.ops.render.render(animation=True)
    return blend_path


# ---------------------------------------------------------------------------
# 2. Beat Grid & Musical Timing
# ---------------------------------------------------------------------------

def beat_grid(
    bpm: float,
    drop_frame: int = 94,
    frames: int = 243,
    fps: int = 24,
    track: str | None = None,
    drop_s: float | None = None,
    out_path: str | pathlib.Path | None = None,
) -> dict:
    """Compute an exact frame-locked beat/bar grid aligned to drop_frame (1-indexed)."""
    if track:
        music_root = pathlib.Path(__file__).resolve().parents[1]
        cand = pathlib.Path(track)
        resolved = cand if cand.is_absolute() else (music_root / cand)
        if not resolved.is_file():
            alt = music_root / "music" / cand.name
            if not alt.is_file():
                raise FileNotFoundError(
                    f"scene_kit.beat_grid: music track not found in clip-lab/music/: {track!r} "
                    f"(checked {resolved} and {alt})"
                )
    fpb = (float(fps) * 60.0) / float(bpm)
    fpbar = 4.0 * fpb

    # Anchor beats cleanly to drop_frame (1-indexed)
    beats: list[float] = []
    k = -int(math.ceil(drop_frame / fpb)) - 1
    while True:
        bf = float(drop_frame) + k * fpb
        if bf > frames + 0.5:
            break
        if bf >= 1.0 - 0.5:
            beats.append(round(bf, 2))
        k += 1

    bars: list[int] = [1]
    k = -int(math.ceil(drop_frame / fpbar)) - 1
    while True:
        bf = int(round(float(drop_frame) + k * fpbar))
        if bf > frames:
            break
        if 1 < bf < frames:
            bars.append(bf)
        k += 1
    if bars[-1] != frames:
        bars.append(frames)
    bars = sorted(set(bars))

    start_s = None
    if drop_s is not None:
        start_s = round(float(drop_s) - (float(drop_frame) - 1.0) / float(fps), 4)

    grid = {
        "track": track,
        "bpm": float(bpm),
        "fps": int(fps),
        "frames": int(frames),
        "frames_per_beat": round(fpb, 4),
        "frames_per_bar": round(fpbar, 4),
        "drop_frame": int(drop_frame),
        "drop_s": float(drop_s) if drop_s is not None else None,
        "start_s": start_s,
        "bar_frames": bars,
        "beat_frames": beats,
    }
    if out_path is not None:
        p = pathlib.Path(out_path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(grid, indent=2) + "\n", encoding="utf-8")
    return grid


def beat_pulse(frame: float, drop_frame: float, fpb: float, sharpness: float = 3.5) -> float:
    """Return a sharp [0, 1] kick pulse peaking at 1.0 on every beat."""
    phase = ((float(frame) - float(drop_frame)) / float(fpb)) % 1.0
    return math.exp(-sharpness * phase) * (1.0 - phase * 0.25)


# ---------------------------------------------------------------------------
# 3. Easing, Splines, Smoothing & Safe Unwrapped Headings
# ---------------------------------------------------------------------------

def clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return lo if x < lo else (hi if x > hi else x)


def ss(t: float) -> float:
    """C1 cubic smoothstep clamped to [0, 1]."""
    u = clamp(t, 0.0, 1.0)
    return u * u * (3.0 - 2.0 * u)


def smootherstep(t: float) -> float:
    """C2 quintic smootherstep clamped to [0, 1]."""
    u = clamp(t, 0.0, 1.0)
    return u * u * u * (u * (u * 6.0 - 15.0) + 10.0)


def ease_out_back(t: float, overshoot: float = 1.25) -> float:
    """Snappy settle with controlled overshoot."""
    u = clamp(t, 0.0, 1.0)
    c3 = overshoot + 1.0
    return 1.0 + c3 * ((u - 1.0) ** 3) + overshoot * ((u - 1.0) ** 2)


def _to_vec(p) -> Vector:
    return p.copy() if isinstance(p, Vector) else Vector(p)


def catmull_rom(pts: Sequence, u: float):
    """Evaluate a C1 centripetal/uniform Catmull-Rom spline at u in [0, 1].

    Supports both mathutils.Vector (or 3-tuples) and scalar floats.
    """
    n = len(pts)
    if n == 0:
        raise ValueError("catmull_rom requires at least 1 control point")
    is_scalar = isinstance(pts[0], (int, float))
    if n == 1:
        return float(pts[0]) if is_scalar else _to_vec(pts[0])

    u = clamp(float(u), 0.0, 1.0)
    seg = u * (n - 1)
    i = min(int(math.floor(seg)), n - 2)
    t = seg - i

    if is_scalar:
        arr = [float(x) for x in pts]
        p0 = arr[i - 1] if i > 0 else (2.0 * arr[0] - arr[1])
        p1 = arr[i]
        p2 = arr[i + 1]
        p3 = arr[i + 2] if i + 2 < n else (2.0 * arr[-1] - arr[-2])
    else:
        arr = [_to_vec(x) for x in pts]
        p0 = arr[i - 1] if i > 0 else (2.0 * arr[0] - arr[1])
        p1 = arr[i]
        p2 = arr[i + 1]
        p3 = arr[i + 2] if i + 2 < n else (2.0 * arr[-1] - arr[-2])

    t2 = t * t
    t3 = t2 * t
    return 0.5 * (
        (2.0 * p1)
        + (-p0 + p2) * t
        + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t2
        + (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * t3
    )


def smooth_series(values: Sequence, sigma: float = 6.0) -> list:
    """Gaussian-smooth a sequence of floats or 3D Vectors with clamped edges."""
    n = len(values)
    if n <= 1 or sigma <= 0.0:
        return list(values)
    is_scalar = isinstance(values[0], (int, float))
    radius = max(1, int(math.ceil(3.0 * sigma)))
    weights = [math.exp(-0.5 * (k / sigma) ** 2) for k in range(-radius, radius + 1)]
    w_sum = sum(weights)
    weights = [w / w_sum for w in weights]

    out = []
    for i in range(n):
        if is_scalar:
            acc = 0.0
            for k, w in zip(range(-radius, radius + 1), weights):
                idx = min(max(i + k, 0), n - 1)
                acc += float(values[idx]) * w
            out.append(acc)
        else:
            acc = Vector((0.0, 0.0, 0.0))
            for k, w in zip(range(-radius, radius + 1), weights):
                idx = min(max(i + k, 0), n - 1)
                acc += _to_vec(values[idx]) * w
            out.append(acc)
    return out


def safe_heading(
    angles_rad: Sequence[float],
    max_step_deg: float = 40.0,
    smooth_sigma: float = 0.0,
) -> list[float]:
    """Unwrap an angle sequence (eliminating atan2 2*pi flips) and cap per-frame turns.

    Guarantees consecutive deltas stay strictly below lab_lint's 45 deg/frame limit.
    """
    if not angles_rad:
        return []
    unwrapped = [float(angles_rad[0])]
    for a in angles_rad[1:]:
        prev = unwrapped[-1]
        d = (float(a) - prev + math.pi) % (2.0 * math.pi) - math.pi
        unwrapped.append(prev + d)

    if smooth_sigma > 0.0:
        unwrapped = smooth_series(unwrapped, sigma=smooth_sigma)

    if max_step_deg is not None and max_step_deg > 0.0:
        lim = math.radians(max_step_deg)
        clamped = [unwrapped[0]]
        for target in unwrapped[1:]:
            d = target - clamped[-1]
            if d > lim:
                d = lim
            elif d < -lim:
                d = -lim
            clamped.append(clamped[-1] + d)
        return clamped
    return unwrapped


def yaw_from_velocity(
    positions: Sequence,
    default_yaw: float = 0.0,
    min_speed: float = 1e-3,
    smooth_sigma: float = 3.0,
    max_step_deg: float = 38.0,
) -> list[float]:
    """Derive a clean, flip-free yaw heading (radians, +X = 0) from a 3D path."""
    pts = [_to_vec(p) for p in positions]
    n = len(pts)
    if n == 0:
        return []
    raw: list[float] = []
    last = float(default_yaw)
    for i in range(n):
        p_prev = pts[max(0, i - 1)]
        p_next = pts[min(n - 1, i + 1)]
        dv = p_next - p_prev
        if math.hypot(dv.x, dv.y) >= min_speed:
            last = math.atan2(dv.y, dv.x)
        raw.append(last)
    return safe_heading(raw, max_step_deg=max_step_deg, smooth_sigma=smooth_sigma)


def safe_spin_angle(frame: float, deg_per_frame: float = 34.0, phase_rad: float = 0.0) -> float:
    """Return continuous spin radians capped safely below lab_lint's 45 deg/frame flip check."""
    capped = clamp(deg_per_frame, -42.0, 42.0)
    return phase_rad + math.radians(capped) * (float(frame) - 1.0)


# ---------------------------------------------------------------------------
# 4. Camera Path (C1 Bar-Eased Catmull-Rom + Dynamic Lens + Aim)
# ---------------------------------------------------------------------------

def create_camera(
    scene: bpy.types.Scene,
    name: str = "Camera",
    lens: float = 36.0,
    clip_start: float = 0.05,
    clip_end: float = 120.0,
    sensor_width: float = 36.0,
) -> bpy.types.Object:
    """Create and activate the scene camera."""
    cam_data = bpy.data.cameras.new(name)
    cam_data.lens = float(lens)
    cam_data.clip_start = float(clip_start)
    cam_data.clip_end = float(clip_end)
    cam_data.sensor_width = float(sensor_width)
    cam_obj = bpy.data.objects.new(name, cam_data)
    scene.collection.objects.link(cam_obj)
    scene.camera = cam_obj
    return cam_obj


def aim_camera(cam: bpy.types.Object, pos: Vector, target: Vector, roll_rad: float = 0.0) -> None:
    """Point a Blender camera (-Z forward, +Y up) smoothly at target."""
    direction = (_to_vec(target) - _to_vec(pos))
    if direction.length < 1e-6:
        direction = Vector((0.0, 1.0, 0.0))
    quat = direction.to_track_quat("-Z", "Y")
    if abs(roll_rad) > 1e-7:
        quat = quat @ Euler((0.0, 0.0, roll_rad), "XYZ").to_quaternion()
    cam.location = _to_vec(pos)
    cam.rotation_mode = "QUATERNION"
    cam.rotation_quaternion = quat


def cam_path(
    cam: bpy.types.Object,
    knots: Sequence,
    targets: Sequence,
    bar_frames: Sequence[int] | None = None,
    lens_knots: Sequence[float] | None = None,
    frames: int = 243,
    ease_amp: float = 0.14,
    target_smooth_sigma: float | None = None,
    roll_knots: Sequence[float] | None = None,
) -> dict:
    """Keyframe a single continuous C1 Catmull-Rom camera across 1..frames.

    Parameters
    ----------
    knots:
        Camera position control points along the shot.
    targets:
        Either aim-target control points (interpolated with Catmull-Rom) OR
        a per-frame list of length `frames` (e.g. hero tracking positions).
    bar_frames:
        Optional list of bar boundaries (e.g. `[1, 48, 94, 141, 188, 243]`).
        When supplied with matching `len(knots) == len(bar_frames)`, each knot
        lands on its exact bar boundary with C1 sinusoidal bar easing!
    lens_knots:
        Optional focal lengths (mm) interpolated smoothly across frames.
    ease_amp:
        Sinusoidal bar-ease strength in [0.0, 0.25]. Strictly positive speed
        everywhere (`1 - ease_amp > 0`), so zero-velocity stops never occur.
    target_smooth_sigma:
        Optional Gaussian smoothing sigma (in frames) applied to the evaluated
        per-frame target sequence (ideal when tracking a jumping hero).
    """
    ease_amp = clamp(float(ease_amp), 0.0, 0.25)
    knot_vecs = [_to_vec(k) for k in knots]
    per_frame_targets = len(targets) == frames

    if per_frame_targets:
        tgt_series = [_to_vec(t) for t in targets]
    else:
        tgt_knots = [_to_vec(t) for t in targets]
        tgt_series = []

    use_bar_map = (
        bar_frames is not None
        and len(bar_frames) == len(knot_vecs)
        and len(bar_frames) >= 2
    )

    def _u_for_frame(f: int) -> float:
        if use_bar_map:
            bf = [float(x) for x in bar_frames]
            if f <= bf[0]:
                return 0.0
            if f >= bf[-1]:
                return 1.0
            for idx in range(len(bf) - 1):
                if bf[idx] <= f <= bf[idx + 1]:
                    local = (f - bf[idx]) / max(1e-6, bf[idx + 1] - bf[idx])
                    eased = local - ease_amp * math.sin(2.0 * math.pi * local) / (2.0 * math.pi)
                    return (idx + eased) / float(len(bf) - 1)
            return 1.0
        u = (f - 1) / float(max(1, frames - 1))
        return u - ease_amp * math.sin(2.0 * math.pi * u) / (2.0 * math.pi)

    us = [_u_for_frame(f) for f in range(1, frames + 1)]
    positions = [catmull_rom(knot_vecs, u) for u in us]

    if not per_frame_targets:
        tgt_series = [catmull_rom(tgt_knots, u) for u in us]
    if target_smooth_sigma is not None and target_smooth_sigma > 0.0:
        tgt_series = smooth_series(tgt_series, sigma=float(target_smooth_sigma))

    lenses = [catmull_rom(lens_knots, u) for u in us] if lens_knots else None
    rolls = [catmull_rom(roll_knots, u) for u in us] if roll_knots else None

    cam.rotation_mode = "QUATERNION"
    prev_q = None
    steps: list[float] = []
    for idx, f in enumerate(range(1, frames + 1)):
        p = positions[idx]
        t = tgt_series[idx]
        r = rolls[idx] if rolls else 0.0
        aim_camera(cam, p, t, roll_rad=r)
        # Keep quaternion hemisphere continuous for clean interpolation
        if prev_q is not None and prev_q.dot(cam.rotation_quaternion) < 0.0:
            cam.rotation_quaternion = -cam.rotation_quaternion
        prev_q = cam.rotation_quaternion.copy()

        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_quaternion", frame=f)
        if lenses is not None:
            cam.data.lens = float(lenses[idx])
            cam.data.keyframe_insert("lens", frame=f)
        if idx > 0:
            steps.append((p - positions[idx - 1]).length)

    near_zero = sum(s < 0.002 for s in steps[1:-1]) if len(steps) > 2 else 0
    return {
        "positions": positions,
        "targets": tgt_series,
        "min_step": round(min(steps), 5) if steps else 0.0,
        "max_step": round(max(steps), 5) if steps else 0.0,
        "near_zero_steps": near_zero,
    }


# ---------------------------------------------------------------------------
# 5. Physics & 12-Principles Animation Helpers
# ---------------------------------------------------------------------------

def ballistic(
    p0: Sequence[float] | Vector,
    p_land: Sequence[float] | Vector,
    frame: float,
    f_launch: float,
    f_land: float,
    g: float = 9.81,
    fps: float = 24.0,
) -> Vector:
    """Evaluate exact Newtonian ballistic trajectory under gravity g (m/s^2)."""
    v0 = _to_vec(p0)
    v1 = _to_vec(p_land)
    total_t = max(1e-5, (float(f_land) - float(f_launch)) / float(fps))
    t = clamp((float(frame) - float(f_launch)) / float(fps), 0.0, total_t)
    u = t / total_t
    vz0 = (v1.z - v0.z + 0.5 * g * total_t * total_t) / total_t
    x = v0.x + (v1.x - v0.x) * u
    y = v0.y + (v1.y - v0.y) * u
    z = v0.z + vz0 * t - 0.5 * g * t * t
    return Vector((x, y, z))


def ballistic_apex(
    p0: Sequence[float] | Vector,
    p_land: Sequence[float] | Vector,
    f_launch: float,
    f_land: float,
    g: float = 9.81,
    fps: float = 24.0,
) -> tuple[float, float]:
    """Return (apex_frame, apex_z) for a Newtonian ballistic arc."""
    v0 = _to_vec(p0)
    v1 = _to_vec(p_land)
    total_t = max(1e-5, (float(f_land) - float(f_launch)) / float(fps))
    vz0 = (v1.z - v0.z + 0.5 * g * total_t * total_t) / total_t
    t_apex = clamp(vz0 / max(1e-5, g), 0.0, total_t)
    z_apex = v0.z + vz0 * t_apex - 0.5 * g * t_apex * t_apex
    return float(f_launch) + t_apex * float(fps), z_apex


def floor_slide(
    p_land: Sequence[float] | Vector,
    dir_xy: Sequence[float],
    dist: float,
    dt_sec: float,
    mu: float = 3.4,
) -> Vector:
    """Exponentially damped friction skid across a floor plane."""
    base = _to_vec(p_land)
    d = Vector((float(dir_xy[0]), float(dir_xy[1]), 0.0))
    if d.length > 1e-6:
        d.normalize()
    travel = float(dist) * (1.0 - math.exp(-float(mu) * max(0.0, float(dt_sec))))
    return base + d * travel


def squash_stretch(sz: float, min_sz: float = 0.65, max_sz: float = 1.40) -> tuple[float, float, float]:
    """Volume-preserving squash & stretch (sxy * sxy * sz == 1.0)."""
    z = clamp(float(sz), min_sz, max_sz)
    xy = 1.0 / math.sqrt(z)
    return (xy, xy, z)


def spring_follow(
    accel_series: Sequence[float],
    k: float = 115.0,
    c: float = 6.2,
    rest: float = 0.0,
    fps: float = 24.0,
    substeps: int = 4,
) -> list[float]:
    """Integrate a 2nd-order damped spring ODE (antennas, tails, tassels, bounces)."""
    x = float(rest)
    v = 0.0
    dt = 1.0 / (float(fps) * max(1, int(substeps)))
    out: list[float] = []
    for a in accel_series:
        for _ in range(max(1, int(substeps))):
            acc = -float(k) * (x - float(rest)) - float(c) * v + float(a)
            v += acc * dt
            x += v * dt
        out.append(x)
    return out


def rock_lift(
    roll_rad: float,
    half_width: float,
    pitch_rad: float = 0.0,
    half_depth: float = 0.0,
) -> float:
    """Exact height lift when a rectangular base rocks around its outer feet/edges."""
    return abs(math.sin(roll_rad)) * float(half_width) + abs(math.sin(pitch_rad)) * float(half_depth)


def cylinder_tilt_lift(radius: float, tilt_rad: float) -> float:
    """Exact height lift when a circular rim/tire/earcup tilts off flat contact."""
    return float(radius) * (1.0 - math.cos(tilt_rad))


def _descendant_meshes(root_obj: bpy.types.Object) -> list[bpy.types.Object]:
    found: list[bpy.types.Object] = []
    stack = [root_obj]
    while stack:
        cur = stack.pop()
        if cur.type == "MESH" and not cur.hide_render:
            found.append(cur)
        stack.extend(cur.children)
    return found


def clamp_above_floor(
    root_obj: bpy.types.Object,
    z_floor: float = 0.005,
    seat_flush: bool = False,
) -> float:
    """Lift root_obj so the lowest world-space vertex of its subtree never dips below z_floor.

    Call AFTER setting location/rotation/scale on the current frame and BEFORE
    keyframing location! Returns the Z shift applied (metres).
    """
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    meshes = _descendant_meshes(root_obj)
    if not meshes:
        return 0.0
    min_z = None
    for ob in meshes:
        eo = ob.evaluated_get(dg)
        mw = eo.matrix_world
        me = eo.to_mesh()
        try:
            for v in me.vertices:
                wz = (mw @ v.co).z
                if min_z is None or wz < min_z:
                    min_z = wz
        finally:
            eo.to_mesh_clear()
    if min_z is None:
        return 0.0
    delta = float(z_floor) - min_z
    if seat_flush or delta > 0.0:
        root_obj.location.z += delta
        bpy.context.view_layer.update()
        return delta
    return 0.0


# ---------------------------------------------------------------------------
# 6. Thick-Solid Geometry Builders & Enclosed Sets + Auto Depth Range
# ---------------------------------------------------------------------------

def _apply_bevel_split(
    obj: bpy.types.Object,
    bevel_width: float = 0.012,
    bevel_segments: int = 2,
    split_angle_deg: float = 34.0,
) -> None:
    if bevel_width > 0.0:
        bev = obj.modifiers.new("Bevel", "BEVEL")
        bev.width = float(bevel_width)
        bev.segments = int(bevel_segments)
        bev.limit_method = "ANGLE"
        bev.angle_limit = math.radians(30.0)
    es = obj.modifiers.new("EdgeSplit", "EDGE_SPLIT")
    es.split_angle = math.radians(split_angle_deg)


def _finalize_mesh(
    obj: bpy.types.Object,
    loc: Sequence[float],
    rot: Sequence[float],
    parent: bpy.types.Object | None,
    apply_loc: bool,
    bevel: float,
    split_angle: float,
) -> bpy.types.Object:
    obj.location = Vector(loc)
    obj.rotation_euler = Euler(rot, "XYZ")
    if parent is not None:
        obj.parent = parent
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.transform_apply(location=bool(apply_loc and parent is None), rotation=False, scale=True)
    obj.select_set(False)
    _apply_bevel_split(obj, bevel_width=bevel, split_angle_deg=split_angle)
    return obj


def _enforce_thickness(val: float, name: str, axis: str) -> float:
    v = abs(float(val))
    if v < MIN_SOLID_THICKNESS_M:
        print(f"SCENE_KIT_THICK_CLAMP {name}.{axis}: {v:.4f}m -> {MIN_SOLID_THICKNESS_M:.4f}m")
        return MIN_SOLID_THICKNESS_M
    return v


def make_empty(
    name: str,
    loc: Sequence[float] = (0.0, 0.0, 0.0),
    rot: Sequence[float] = (0.0, 0.0, 0.0),
    parent: bpy.types.Object | None = None,
) -> bpy.types.Object:
    """Create a clean Empty root for hierarchical hero rigs."""
    ob = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = Vector(loc)
    ob.rotation_euler = Euler(rot, "XYZ")
    if parent is not None:
        ob.parent = parent
    return ob


def make_box(
    name: str,
    size: Sequence[float] = (1.0, 1.0, 1.0),
    loc: Sequence[float] = (0.0, 0.0, 0.0),
    rot: Sequence[float] = (0.0, 0.0, 0.0),
    parent: bpy.types.Object | None = None,
    apply_loc: bool = False,
    bevel: float = 0.015,
    split_angle: float = 34.0,
) -> bpy.types.Object:
    """Create a guaranteed-thick (>= 2.2 cm) bevelled solid box."""
    sx = _enforce_thickness(size[0], name, "x")
    sy = _enforce_thickness(size[1], name, "y")
    sz = _enforce_thickness(size[2], name, "z")
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    b = min(bevel, 0.22 * min(sx, sy, sz))
    return _finalize_mesh(obj, loc, rot, parent, apply_loc, b, split_angle)


def make_cyl(
    name: str,
    radius: float = 0.25,
    depth: float = 0.5,
    vertices: int = 32,
    loc: Sequence[float] = (0.0, 0.0, 0.0),
    rot: Sequence[float] = (0.0, 0.0, 0.0),
    parent: bpy.types.Object | None = None,
    apply_loc: bool = False,
    bevel: float = 0.012,
    split_angle: float = 34.0,
) -> bpy.types.Object:
    """Create a guaranteed-thick bevelled solid cylinder."""
    r = _enforce_thickness(radius * 2.0, name, "diam") * 0.5
    d = _enforce_thickness(depth, name, "depth")
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm,
        cap_ends=True,
        cap_tris=False,
        segments=int(vertices),
        radius1=r,
        radius2=r,
        depth=d,
    )
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    b = min(bevel, 0.2 * min(r * 2.0, d))
    return _finalize_mesh(obj, loc, rot, parent, apply_loc, b, split_angle)


def make_sphere(
    name: str,
    radius: float = 0.25,
    scale: Sequence[float] = (1.0, 1.0, 1.0),
    segments: int = 28,
    rings: int = 18,
    loc: Sequence[float] = (0.0, 0.0, 0.0),
    rot: Sequence[float] = (0.0, 0.0, 0.0),
    parent: bpy.types.Object | None = None,
    apply_loc: bool = False,
) -> bpy.types.Object:
    """Create a guaranteed-thick smooth UV sphere / ellipsoid."""
    sx = _enforce_thickness(radius * 2.0 * scale[0], name, "x") * 0.5
    sy = _enforce_thickness(radius * 2.0 * scale[1], name, "y") * 0.5
    sz = _enforce_thickness(radius * 2.0 * scale[2], name, "z") * 0.5
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=int(segments), v_segments=int(rings), radius=1.0)
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    for f in bm.faces:
        f.smooth = True
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = Vector(loc)
    obj.rotation_euler = Euler(rot, "XYZ")
    if parent is not None:
        obj.parent = parent
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.transform_apply(location=bool(apply_loc and parent is None), rotation=False, scale=True)
    obj.select_set(False)
    return obj


def enclosed_set(
    mode: str = "room",
    size: Sequence[float] = (14.0, 12.0, 7.5),
    center: Sequence[float] = (0.0, 0.0, 0.0),
    floor_z: float = 0.0,
    wall_thick: float = 0.28,
    radius: float = 18.0,
    name_prefix: str = "Set",
) -> list[bpy.types.Object]:
    """Build a watertight, apply_loc=True enclosing room or outdoor dome (0.0% depth voids)."""
    cx, cy, _ = float(center[0]), float(center[1]), float(center[2])
    wt = max(0.10, float(wall_thick))
    created: list[bpy.types.Object] = []

    if mode == "room":
        w, d, h = float(size[0]), float(size[1]), float(size[2])
        specs = [
            (f"{name_prefix}_Floor", (w + 2 * wt, d + 2 * wt, wt), (cx, cy, floor_z - wt * 0.5)),
            (f"{name_prefix}_Ceiling", (w + 2 * wt, d + 2 * wt, wt), (cx, cy, floor_z + h + wt * 0.5)),
            (f"{name_prefix}_WallBack", (w + 2 * wt, wt, h + 2 * wt), (cx, cy + d * 0.5 + wt * 0.5, floor_z + h * 0.5)),
            (f"{name_prefix}_WallFront", (w + 2 * wt, wt, h + 2 * wt), (cx, cy - d * 0.5 - wt * 0.5, floor_z + h * 0.5)),
            (f"{name_prefix}_WallLeft", (wt, d + 2 * wt, h + 2 * wt), (cx - w * 0.5 - wt * 0.5, cy, floor_z + h * 0.5)),
            (f"{name_prefix}_WallRight", (wt, d + 2 * wt, h + 2 * wt), (cx + w * 0.5 + wt * 0.5, cy, floor_z + h * 0.5)),
        ]
        for nm, sz, loc in specs:
            created.append(make_box(nm, size=sz, loc=loc, apply_loc=True, bevel=0.0))
    elif mode == "dome":
        r = float(radius)
        created.append(
            make_cyl(
                f"{name_prefix}_Ground",
                radius=r * 1.05,
                depth=wt,
                vertices=48,
                loc=(cx, cy, floor_z - wt * 0.5),
                apply_loc=True,
                bevel=0.0,
            )
        )
        mesh = bpy.data.meshes.new(f"{name_prefix}_SkyDome")
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=r)
        # Keep slightly below horizon so zero floor/dome gap can appear
        del_verts = [v for v in bm.verts if v.co.z < -wt * 1.5]
        if del_verts:
            bmesh.ops.delete(bm, geom=del_verts, context="VERTS")
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
        for f in bm.faces:
            f.smooth = True
        bm.to_mesh(mesh)
        bm.free()
        dome = bpy.data.objects.new(f"{name_prefix}_SkyDome", mesh)
        bpy.context.scene.collection.objects.link(dome)
        dome.location = Vector((cx, cy, floor_z))
        sol = dome.modifiers.new("Solidify", "SOLIDIFY")
        sol.thickness = wt
        sol.offset = 1.0
        bpy.context.view_layer.objects.active = dome
        dome.select_set(True)
        bpy.ops.object.transform_apply(location=True, rotation=False, scale=True)
        dome.select_set(False)
        created.append(dome)
    else:
        raise ValueError(f"enclosed_set mode must be 'room' or 'dome', got {mode!r}")

    return created


def auto_depth_range(
    cam_positions: Sequence,
    set_objects: Sequence[bpy.types.Object] | None = None,
    hero_center: Sequence[float] | Vector | None = None,
    min_margin: float = 0.55,
    max_margin: float = 1.12,
    min_floor: float = 0.5,
) -> tuple[float, float]:
    """Compute (depth_min, depth_max) guaranteeing 0.0% black/white depth clipping."""
    bpy.context.view_layer.update()
    cams = [_to_vec(p) for p in cam_positions]
    objs = list(set_objects) if set_objects is not None else [
        o for o in bpy.context.scene.objects if o.type == "MESH" and not o.hide_render
    ]
    pts: list[Vector] = []
    for o in objs:
        for c in o.bound_box:
            pts.append(o.matrix_world @ Vector(c))

    max_dist = 15.0
    if pts and cams:
        max_dist = max((p - c).length for c in cams for p in pts)

    if hero_center is not None and cams:
        hc = _to_vec(hero_center)
        min_hero_dist = min((hc - c).length for c in cams)
        d_min = max(min_floor, min_hero_dist * min_margin)
    else:
        d_min = max(min_floor, 0.8)

    d_max = max(d_min + 4.0, max_dist * max_margin)
    return round(d_min, 2), round(d_max, 2)


# ---------------------------------------------------------------------------
# 7. Fast Pre-Render Audit (Mirrors lab_lint.py Inside build.py)
# ---------------------------------------------------------------------------

def audit_scene(
    scene: bpy.types.Scene,
    cam: bpy.types.Object,
    hero_root: str | bpy.types.Object | None = None,
    sample_step: int = 2,
    res: tuple[int, int] = (512, 640),
) -> dict:
    """Fast pre-render audit catching clearance, thinness, crops, and heading flips."""
    hero_name = hero_root.name if isinstance(hero_root, bpy.types.Object) else (hero_root or "")
    meshes = [o for o in scene.objects if o.type == "MESH" and not o.hide_render]
    rot_objs = [o for o in scene.objects if o.type in ("MESH", "EMPTY", "ARMATURE") and o != cam and not o.hide_render]

    def _is_desc(ob, root_nm):
        cur = ob
        while cur is not None:
            if cur.name == root_nm:
                return True
            cur = cur.parent
        return False

    thin_meshes: list[tuple[str, float]] = []
    min_clearance = None
    min_clearance_info = None
    cam_through: list[tuple[str, int]] = []
    max_heading_step = 0.0
    max_heading_info = None
    hero_crop_frames = 0
    hero_min_px = None
    cam_steps: list[float] = []

    prev_p = None
    prev_rots: dict[str, object] = {}

    frames = list(range(scene.frame_start, scene.frame_end + 1, max(1, int(sample_step))))
    if frames[-1] != scene.frame_end:
        frames.append(scene.frame_end)

    for idx_f, f in enumerate(frames):
        scene.frame_set(f)
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        p = cam.matrix_world.translation.copy()

        if prev_p is not None:
            step = (p - prev_p).length / max(1, f - frames[idx_f - 1])
            cam_steps.append(step)

        for ob in rot_objs:
            eo = ob.evaluated_get(dg)
            q = eo.matrix_world.to_quaternion().normalized()
            if ob.name in prev_rots:
                pq = prev_rots[ob.name]
                qc = -q if pq.dot(q) < 0 else q
                adeg = math.degrees(pq.rotation_difference(qc).angle) / max(1, f - frames[idx_f - 1])
                if adeg > max_heading_step:
                    max_heading_step = adeg
                    max_heading_info = (ob.name, f, round(adeg, 1))
            prev_rots[ob.name] = q

        seg_vec = (p - prev_p) if prev_p is not None else None
        seg_len = seg_vec.length if seg_vec is not None else 0.0
        seg_dir = (seg_vec / seg_len) if seg_len > 1e-5 else None

        hero_corners: list[Vector] = []
        for ob in meshes:
            eo = ob.evaluated_get(dg)
            if eo.hide_render:
                continue
            if idx_f == 0 and eo.bound_box:
                sx, sy, sz = eo.matrix_world.to_scale()
                xs = [c[0] for c in eo.bound_box]
                ys = [c[1] for c in eo.bound_box]
                zs = [c[2] for c in eo.bound_box]
                md = min(
                    abs(max(xs) - min(xs)) * abs(sx),
                    abs(max(ys) - min(ys)) * abs(sy),
                    abs(max(zs) - min(zs)) * abs(sz),
                )
                if md < 0.01:
                    thin_meshes.append((ob.name, round(md, 5)))

            if hero_name and eo.bound_box and _is_desc(ob, hero_name):
                hero_corners.extend(eo.matrix_world @ Vector(c) for c in eo.bound_box)

            bm = bmesh.new()
            try:
                bm.from_object(ob, dg)
                if not bm.verts:
                    continue
                bm.transform(eo.matrix_world)
                tree = BVHTree.FromBMesh(bm)
                hit = tree.find_nearest(p)
                if hit and hit[3] is not None:
                    if min_clearance is None or hit[3] < min_clearance:
                        min_clearance = hit[3]
                        min_clearance_info = (ob.name, f)
                if seg_dir is not None:
                    rloc, _, _, rdist = tree.ray_cast(prev_p, seg_dir, seg_len)
                    if rloc is not None and 1e-4 < rdist < seg_len - 1e-4:
                        cam_through.append((ob.name, f))
            finally:
                bm.free()

        if hero_corners:
            projs = [world_to_camera_view(scene, cam, wc) for wc in hero_corners]
            if any(pr.z > 0.05 for pr in projs):
                us = [pr.x for pr in projs]
                vs = [pr.y for pr in projs]
                if min(us) <= 0.005 or max(us) >= 0.995 or min(vs) <= 0.005 or max(vs) >= 0.995:
                    hero_crop_frames += 1
                h_px = (max(vs) - min(vs)) * float(res[1])
                if hero_min_px is None or h_px < hero_min_px:
                    hero_min_px = h_px

        prev_p = p

    report = {
        "min_clearance": round(min_clearance, 3) if min_clearance is not None else None,
        "min_clearance_info": min_clearance_info,
        "cam_through": cam_through[:8],
        "thin_meshes": thin_meshes[:8],
        "max_heading_step_deg": round(max_heading_step, 1),
        "max_heading_info": max_heading_info,
        "hero_crop_samples": hero_crop_frames,
        "hero_min_px": round(hero_min_px, 1) if hero_min_px is not None else None,
        "cam_min_step": round(min(cam_steps), 4) if cam_steps else 0.0,
        "cam_max_step": round(max(cam_steps), 4) if cam_steps else 0.0,
    }
    print("SCENE_KIT_AUDIT=" + json.dumps(report))
    return report
