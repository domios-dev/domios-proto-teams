# Animation, World Building & EEVEE Next Cinematography Pipeline

## Start with a whole-scene motion study

Use `docs/blockout-first.md`. Test action, pacing, cut direction and sightlines in rough geometry before investing in asset refinement or final animation.

## A. Character Animation & Physics Discipline (`animator`)
1. **Pure-FK Relaxed Arms (Kill Robotic A-Pose):**
   - Keep humanoid arms in Pure-FK relaxed pendulums (`upper_arm`, `forearm` in `'YXZ'` hinge plane, natural elbow curve) everywhere except tight prop-contact IK windows.
2. **2D Direction-Aware Grounded Locomotion:**
   - Align walk cycles dynamically with velocity direction (forward, reverse, sidestep) with Pythagorean zero-overstretch IK legs and 3-frame delayed chest/spine follow-through.
   - Maintain calm realistic walk speeds (`~0.9–1.35 m/s`, never accidental teleport sprints), smooth monotonic pivots (`< 280 deg/s`, zero spin oscillation), and `CONSTANT` interpolation on hard cut boundaries.
3. **Millimeter Hand-to-Prop Contacts:**
   - Attach every carried or manipulated prop via a bone-parented Empty socket (`Sock_<Char>_HandL/R` + `COPY_TRANSFORMS` `CONSTANT 0->1->0`).
   - Outside the active hold window, key BOTH constraint `influence = 0.0` AND `hide_render` / `hide_viewport = True` (`CONSTANT`) on the prop and all child meshes so stowed props never ghost back on camera.
4. **Readable Stylised Feature Acting Beats:**
   - Stagger reactions across multi-character casts (lead looks first, others follow `8–16f` later).
   - Give every reaction clear causal beats (focus → hear/over-shoulder turn with torso+head readable in camera → recognition nod → deliberate prop grab → clean exit).
   - Avoid flat mannequin rows in group shots: stage asymmetric triangles with distinct resting stances (contrapposto, hands on belt/hip, half-step forward).
5. **Believable Consistent World Physics & Camera Discipline:**
   - Physics are checked **first** at every gate: every lift, landing, impulse, recoil, hinge, weight shift and dust/fluid response must respect one consistent world gravity and momentum.
   - Camera paths are confident, eased (`1` deliberate move per bar or story beat, Catmull-Rom clay-locked trajectories), zero wobble/drift, zero clip-through walls or floors.
6. **Mandatory Kinematics & Lint Audit:** Run automated full-episode kinematics verification (`fast_runs=[]`, `spins=0`, `leg_over=0`, `back_knee=0`, `armR_over=0`) and, for clay-to-render shots, all 10 `lab_lint` checks (`0` errors) before handoff.

## B. Environment, Set-Dressing & Lighting (`env_artist`)
1. **Real Art-Directed Enclosed Sets (Never Bare Void Studios):**
   - Every shot lives in a real enclosed environment (walls, ceiling/sky, floor, horizon props, foreground framing) so camera swings never expose an infinite grey void or depth collapse (`Z` depth auto-calibrated cleanly across foreground/midground/background).
   - Audit every shot camera first: render Before frames across all shot cameras (`S01..S0N`) plus a top-down blueprint before editing.
2. **Break Clone-Instancing Lockstep:** Decouple repetitive shared-mesh hero/MG/BG clusters (`make_single_user`) and apply deterministic asymmetric yaw/scale rhythm across props and skyline silhouettes so moving or styling one never drags clones in lockstep.
3. **Clean Architectural World Language:**
   - Integrate modular ground/street/curb kits flush at exact deck elevation with zero character path clipping.
   - Hide legacy floor noise, blinding white strips, and random floating dots.
   - Keep foreground, midground, and background clearly separated with dark matte ground breathing room, bold silhouettes against light, and clean leading lines.
4. **Glossy Reflective & Weathered PBR Shaders + Deakins Contrast:**
   - Give hero surfaces tactile reflective response (lacquered metal, ceramic glaze, wet pavement, glass specular kicks) balanced against weathered matte ground roughness/micro-bump (no flat plastic mockup look).
   - Separate warm tungsten practical light pools from cool nocturnal moonlight/indigo sky gradients; tame pure-white emissives into saturated restrained accents.
5. **EEVEE Next NaN-Safety Lock (RTX GPUs):**
   - `use_raytracing = False`, `clamp_surface_direct <= 2.5`, `clamp_surface_indirect <= 1.5`, camera `dof.use_dof = False`, Compositor `GLARE` muted, `AgX - Medium High Contrast`.
   - For close-up hero face lighting, avoid tight-spread `AREA` lights (trigger LTC NaN blocks); use soft-radius `POINT` lights (`use_shadow=False`, low `specular_factor`, high `diffuse_factor`) strictly keyed `CONSTANT` ON for the close-up frame range only.
6. **Idempotent Delivery:** Deliver every world upgrade as a single idempotent Python script verified across 2 consecutive passes plus a full Before/After shot comparison sheet.
