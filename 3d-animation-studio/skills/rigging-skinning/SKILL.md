---
name: rigging-skinning
description: Production character and mechanical rigging in Blender 4.5+, EU-legal neural auto-rigging (Make-It-Animatable v1 / UniRig), exact L/R bone symmetry, anatomical foot/ankle pivots, layered rigid armor and independent coat-skirt rigs, facial/eye controls, and animated glTF export.
---

# Rigging, Skinning & Deformation Standards

Core principle: **Clean layered topology first, `0.000 mm` mirrored pivots second, independent rigid/cloth weighting third, ruthless trap-angle stress tests before animation.**

## 1. EU-Legal Commercial Auto-Rigging
- **Approved MIT weights:** `Make-It-Animatable v1` (~1.6s, ~3.5 GB VRAM — 52 humanoid joints including clavicles, 30 fingers, toes + normal-aware skinning weights) and `UniRig` (MIT backup for non-humanoids/creatures). Never double-softmax already-normalized probability outputs; apply spatial guards so boot soles never bind to head bones.
- **Disqualified:** `Hunyuan3D-2.1/2mv` & `TripoSG` (EU territory exclusions), `RigAnything` (non-commercial research only).

## 2. Quantitative Skeleton & Weight Gates
- **Exact L/R Mirror Symmetry (`<= 0.1 mm`):** Strictly center midline bones (`X = 0.000`) and mirror-average every `.L/.R` head and tail.
- **Anatomical Foot & Toe Pivots:** Place `foot.L/R` head at the true ankle hinge (`Z ~ 75–90 mm` above sole, NEVER floating in mid-shin), tail at ball of foot (`Z ~ 25 mm`), and `toe.L/R` strictly horizontal forward along the sole (`tail.z <= head.z`). Blend ankle/cuff weights cleanly across `±25°` flex with a continuous inner gusset so flexing never opens a gap hole.
- **Rigid Head, Armor & Layered Clothing:**
  - Weight the head `100%` rigidly to `head` (`head_neck_weights = 0`) so extreme `35°` head turns produce `0.0 mm` headgear/chin-strap shear.
  - Never weld rigid shoulder armor or knee guards into deforming skin/fabric weights. Bind pauldrons rigidly (`1.0`) to damped `pauldron.L/R` helper bones (paired with `±20–24°` clavicle lift on reaches `> 110°`) over centered spherical deltoid shoulder domes (`0` armpit flaps in `OVERHEAD_145`).
  - Articulate knee shields smoothly across the knee hinge (`thigh <-> shin` bisector) so `Stride 32°` and `Squat 110°` wrap snugly with `0 mm` trouser clipping and `0` floating shark-fins.
  - Weight independent coat skirts strictly to `pelvis` + dedicated `skirt_front/side/back.L/R` deform bones (`0%` thigh welding, `0` cross-thigh dual-weighted verts) over separate intact trousers stopped cleanly inside the boot shaft (`0` `+22°` rear heel poke-through).
- **Corrective Smooth Hygiene:** Use `CorrectiveSmooth` with **`rest_source = 'ORCO'`** (`factor ~0.28`, `iterations = 3`) masked strictly to narrow joint creases on organic humanoids (never unbound `BIND`, never on rigid mechanical robots). Limit to `<= 4` deform influences/vert, `0` zero-weight verts.

## 3. Eyes, Expressions & Mechanical Drones
- **Humanoids:** Seat separate corneal eyeball spheres (`eye.L/R` gaze bones, dark limbal ring, rich radial iris, catchlights) behind blueprint-matched calm-alert almond upper eyelids (~25% iris overlap at rest, smooth lateral corners, dark lash rim) + watertight **3D sculpted quad eyebrows** (`Focus_Brow` deforming). Author `Blink_L/R` using a **spherical polar arc (`radius + 1.5 mm`)** so `Blink = 1.0` closes **100%** cleanly over the cornea (`0%` open, zero eyeball poke-through).
- **Mechanical Drones / Bots:** Use `1.0` rigid single-bone weights, `0.000 mm` centered wheel/rotor axes, exact caster gear ratios, and child bone-scaled OLED eye meshes inside a recessed clearcoat glass visor (`0.0001` hidden scale inside chassis).

## 4. Animated glTF/GLB Review Delivery
- Have `animator` author 4 physically grounded looping NLA clips @ `24 fps` (`00_Showcase`, `01_Idle`, `02_Walk/Roll`, `03_Action` — true heel-to-toe roll, hip bob/sway, Pure-FK arm lag, skirt follow-through, natural blinks) exported with `export_animation_mode='NLA_TRACKS'`, `export_bake_animation=True`, `export_optimize_animation_size=False`, and WebP/2K textures (`~6–10 MB` web target).
- Always verify via **factory-scene GLB re-import** and inspect ALL trap angles (Canon `#01` & 4-angle Blueprint side-by-side, `35°` Turn + Smile, Back of Head, Back of Waist, `Blink=1.0`, `Stride 32°` & `Squat 110°` knees, `Boot Flex +22°` rear heel, `Hand Curl`, `Overhead 145°` front/back) before submission. Never publish rig-test MP4s to review galleries.
