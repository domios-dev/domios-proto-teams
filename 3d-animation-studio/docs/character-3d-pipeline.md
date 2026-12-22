# 3D Character, Robot & Prop Production Pipeline

## When to build

Use editable proxies to establish scale, articulation and placement in the shot first. Detailed production methods below begin after the relevant SHAPES APPROVED decision. See `docs/blockout-first.md`.

## A. Hard-Surface Robots, Drones, Props & Modular Kits (Pure Blender CAD)
1. Model in pure Blender 4.5+ Python `bmesh` + Bevel/Subdiv modifiers with clean quad loops and smooth shading (`Shade Auto Smooth`).
2. Verify geometry quantitatively before handoff: `0` boundary holes, `0` non-manifold edges, `0` n-gons, `0` internal cavities (raycast check).
3. For drones/bots with expressive eyes: build a **real recessed curved clearcoat glass visor** with child bone-scaled inside-glass OLED eye expression meshes (`Neutral`, `Happy ^ ^`, `Curious`, `Scan`), scaling inactive expressions cleanly to `0.0001` inside the chassis so Three.js plays live eye swaps.
4. For wheeled/multi-legged bots: center wheel hubs to `0.000 mm` wobble, compute exact caster gear ratios, and verify flat-footed IK contact at `Z = 0.000`.
5. Keep `Sheen Weight = 0.0` on all dark fabrics/plastics so `KHR_materials_sheen` does not wash dark materials grey in glTF/Three.js.

## B. Organic Stylised Humanoids (Blueprint-Locked Likeness Local MIT Pipeline)
Single-image full-body 3D scans starve the face of voxel resolution and melt rigid armor, boots, hands and layered cloth into one lump — while rebuilding faces/headgear freehand "by eye" loses canonical likeness. Always build episode humanoids in **three Blueprint-Locked layers**:

### Layer 1: Dual 1M 3D Blueprints + Symmetrical Face Sculpt Transfer (`rigger_3d`)
1. **Clean 1024×1024 Alpha Inputs:** Front full-body turnaround with naturally relaxed 5-finger hands (no floor shadow line) + dedicated native `1024×1024` `#01` Master Face bust (outer-border flood matte only so dark skin tones stay intact).
2. **High-Poly Split Blueprints (`TRELLIS.2-4B`, MIT, `low_vram=True`):**
   - Body: `1536_cascade` (~4 GB VRAM, ~64s) → 1M-face sculpted garment/body blueprint.
   - Dedicated Hero Head: `1024_cascade` (~5.3 GB VRAM, ~69s) → 1M-face Hero Bust blueprint (~99% canonical 4-angle face/headgear/collar/pauldron silhouette). Export the exact head-alignment manifest so `modeler_3d` works in the identical millimeter space.
3. **1:1 Blueprint-Snapped Clean Quad Face (`0` Holes, `0` N-gons, `X = 0.000`):**
   - Pre-weld `xatlas` UV-seam slits (`dist = 0.0015m`) BEFORE any remesh.
   - Snap the clean quad face mask directly onto the symmetrized skin-only 1M Hero Bust so cheekbones, V-jawline, slender nose, and serene lip line match canon 1:1.
   - Sculpt calm-alert almond upper eyelids (~25% iris coverage + dark lash rim + smooth lateral corners) over recessed corneal eyeballs (rich radial iris, dark limbal ring, catchlights), plus watertight **3D sculpted quad eyebrows** casting real Contact AO (never blurry painted brow smudges).
   - Separate intact underlying trousers cleanly beneath the waist, stopping cleanly inside the boot shaft so `+22°` ankle flex never pokes through the rear heel.

### Layer 2: Blueprint-Locked Hard-Surface CAD Armor, Boots, Hands & Unified Garments (`modeler_3d`)
Fit every silhouette-defining piece **1:1 directly against the aligned 1M Hero Bust & Body Blueprint** (`pose_position='REST'`, mirrored `<= 0.1 mm` across `X = 0`, verified via a **2×4 identical-camera overlay: `Front | 3/4 | Side | Back`**). **Avoid the Frankenstein Grafting Trap:** never leave butchered scan torsos/belts/headbands under CAD parts and never use binary pixel-threshold albedo masks:
- **Headgear & Collar:** Bold faceted brow crest + dual rear straps matching blueprint profile 1:1, concentric earpods with **real emissive LED rings (`Emission >= 4.0`) angled `+15°` forward** so they read clearly in 3/4 portraits, **flat-tapered inlaid jawline ribbon (`<= 1.5 mm` gap)**, and flared open-V collar over a dark matte ribbed turtleneck.
- **Unified Tailored Garments & Spherical Deltoid Domes:** Clean pure-quad bodice/sleeves using **spherical deltoid shoulder domes centered strictly on `upper_arm.L/R` pivots** (`0.0 mm` armpit flaps at `OVERHEAD_145`) + independent double-sided coat skirt (`+14–18 mm` thigh clearance & rear vent) over intact separate trousers.
- **Armor, Bracers, Boots & 1-Piece Hands:** Blueprint-width sculpted pauldrons (`+7 mm` radial clearance), belt + asymmetric gear, forearm bracers with glowing LED strips, articulated knee guards, sleek architectural CAD boots flush at `Z = 0.000`, and **single 1-component watertight 5-finger gloved hands** with rounded thumbs.

### Layer 3: Symmetrical Rig, Hybrid 1M Bake & Animator Physical NLA GLB (`rigger_3d` + `animator`)
1. Run **`Make-It-Animatable v1` (MIT, ~1.6s, ~3.5 GB VRAM)** on the body for 52 Mixamo joints + normal-aware skinning weights (never double-softmax normalized outputs; enforce `<= 0.1 mm` L/R symmetry; `foot.L/R` head at true ankle `Z ~ 78–85 mm`, horizontal `toe.L/R`).
2. **Zero-Shear Head & Articulated Armor:** Weight the head `100%` rigidly to `head` (`head_neck_weights = 0` → `0.0 mm` chin-strap shear at `35°` yaw); bind pauldrons rigidly to damped `pauldron.L/R` helpers (paired with `±20–24°` clavicle lift on reaches `> 110°`); weight coat skirt exclusively to `skirt_front/side/back.L/R` bones (`0%` thigh weld); articulate knee shields smoothly across the knee hinge (`0` clipping, `0` shark-fins); calibrate `Blink_L/R` (`100%` sealed polar arc) + `Squint`, `Smile_Subtle`, `Focus_Brow`, `Mouth_Open`.
3. **Hybrid Track B Look-Dev (`Cycles CUDA Selected-to-Active`):** Bake `16-bit` raw Tangent Normal + AO from the 1M `TRELLIS.2` body onto clean pure-quad garments (organic elbow/coat folds over fine micro-canvas weave, `Sheen = 0.0`), protect CAD metal/boots/hands with anisotropic brushed satin metal & pebbled leather, and keep skin velvety matte (`Roughness 0.66–0.84`, `Specular IOR ~0.22`, `Subsurface = 0.0` in EEVEE, cranium crown `AO >= 0.96`).
4. **Animator-Authored Physical NLA GLB (`~6–10 MB` WebP):** Have `animator` author the 4 looping review clips (`00_Showcase`, `01_Idle`, `02_Walk`, `03_Action` — true heel-to-toe roll, hip bob/sway, Pure-FK arm lag, skirt follow-through, natural blinks) with `export_animation_mode='NLA_TRACKS'`, `export_bake_animation=True`, `export_optimize_animation_size=False`, and verify via factory-scene GLB re-import.

## C. Schematic Clay Mode (Neural Clip Lab & Previs)
When a shot will be rendered through the neural clay-to-render pipeline (`MiniMax H3 Ref2VA` or `LTX-2.5` rigid), do **not** burn hours on final CAD bevel polish: schematic boxing/primitives via `skills/clip-lab-scene-kit/scene_kit.py` are explicitly sufficient as long as silhouettes read cleanly (`>= 40 px` moving elements, `>= 2–3 cm` thickness), the set is enclosed (never a void), physics are weighty, and the camera is confident.
