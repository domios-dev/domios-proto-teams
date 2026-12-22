---
name: blender-3d
description: Headless Blender 4.5+ scene construction, clean primitive and hard-surface bmesh blocking, fast Workbench matte clay + clamped 16-bit Z depth passes, Catmull-Rom clay-locked camera paths, and lab_lint preflight checks.
---

# Blender 4.5+ Fast Workbench Clay & Scene Building

## Before modeling

Start with a whole-scene blockout, even for direct 3D delivery. Use simple editable volumes until the Producer has reviewed the real camera, timing, contacts and silhouettes. Only then begin isolated production meshes.

## 1. Core Scene Discipline
- Run headless Blender (`<blender> -b --python build.py`) so every build is deterministic and append-only (`ideas/<idea>/vNNN/scene.blend`).
- Match frame 0 to the source post's exact recognizable landmarks (`abs(x_clay/W - x_src/W) <= 0.03`). Never paste a photo onto a plane inside a 3D world.
- **Real Art-Directed Sets & Non-Mockup Heroes:** Never stage a hero inside a bare void studio or ship crude box-mockup heroes. Build grounded art-directed sets with real architecture/depth layers, and model crisp beveled/sculpted hero silhouettes with glossy reflective material response ready to catch motivated highlights.

## 2. Fast Workbench Clay + Clamped Z Depth
- Render clay strictly with `BLENDER_WORKBENCH` (flat neutral matte material, shadows **off**, cavity/AO **off**), `512×640` (4:5), `243` frames (`10.125 s` @ `24 fps`). **Never use Cycles for clay.**
- Export a same-camera 16-bit clamped Z depth pass (`0.4–12 m` interior, `1–65 m` exterior), near = white / far = black, finite values only.
- Delete source lights from the clay render state and exclude all VFX/volume helpers (`VFX`, `Steam`, `Spark`, `Dust`, `Beam`, `Glow`, `Volume`, `Wave`) from clay and depth collections.
- Iterate on sparse preview contact sheets (every 10–20 frames) before rendering the full 243 frames once for Clay Gate.

## 3. Geometry, Contacts & Catmull–Rom Camera Hygiene
- **Grounding:** `abs(part_bottom_z - support_top_z) <= 0.01 m` at f0, every contact/apex, and f242; connected attachments `<= 0.02 m`.
- **Zero depth slits & pop-ins:** Overlap joined wall seams (`<= 0.001 m`) so zero interior black void leaks appear in depth; never keyframe `hide_render` to pop props in/out.
- **One continuous camera:** Use ONE Catmull–Rom path with rhythmic ease-out snaps on Style v2 bar lines, zero edit cuts, `min_clearance >= 0.45 m` (`>= 0.60 m` around walls/portals), and active motion across the `1–2 s` clay reveal window.
- **Keyframes at their own frame indices:** Export clean reference stills at the exact frame indices of key beats/drop poses for Art Director keyframing.
- Run `python <workspace>/lab_lint.py <idea>/job.json --export <idea>/vNNN --scene <idea>/vNNN/scene.blend` before submitting to Critic Clay Gate.
