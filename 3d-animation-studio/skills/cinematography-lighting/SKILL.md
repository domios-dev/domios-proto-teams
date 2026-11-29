---
name: cinematography-lighting
description: Cinematic 3D composition, Deakins warm/cool lighting contrast, EEVEE Next AgX NaN-safe rendering, FG/MG/BG set-dressing, clone-instancing decoupling, weathered PBR materials, and Murch dramaturgy for animated episodes.
---

# Cinematography, Lighting & Environment Art

## 1. World Audit & Clone-Instancing Decoupling
- Before editing a scene, render Before frames across **all active shot cameras** plus an overhead layout blueprint.
- **Kill Uniform Clone Lockstep:** Run `make_single_user` on repetitive shared-mesh FG/MG/BG props and skyline towers, then apply deterministic asymmetric yaw/scale variation so the world reads as lived-in architecture rather than copy-pasted grids.

## 2. Calm Architectural Set-Dressing & Value Hierarchy
- Establish clear **Foreground / Midground / Background** depth layers with clean leading lines toward the subject.
- Keep walking decks and walls calm and dark matte so hero silhouettes and eyes read instantly — **ban busy glowing floor dots, dense circuit spaghetti, harsh pure-white floor strips, and visual clutter** competing with faces.
- Place real 3D foreground framing props in Blender (so downstream AI video passes never hallucinate or drop foreground objects mid-clip).

## 3. Weathered PBR & Deakins Warm/Cool Contrast
- Break flat CG plastic and mirror floor glare with subtle procedural roughness and micro-bump weathering.
- Separate **warm practical tungsten light pools** (interiors, lamps, workbenches, thresholds) from **cool nocturnal moonlight / midnight-indigo sky gradients**.
- Tame blown-out pure-white beacons into saturated, restrained emissive accents so AgX highlights stay cinematic.

## 4. EEVEE Next AgX NaN-Safety (RTX GPUs)
- Lock these scene settings to eliminate EEVEE Next NaN artifact blocks:
  - `scene.eevee.use_raytracing = False`
  - `scene.eevee.clamp_surface_direct <= 2.5`
  - `scene.eevee.clamp_surface_indirect <= 1.5`
  - `camera.data.dof.use_dof = False` (all cameras)
  - Compositor `GLARE` nodes muted
  - Color Management: `AgX` / `AgX - Medium High Contrast`
- **Close-Up Hero Face Lighting:** Never place tight-spread `AREA` lights on hero close-ups (causes LTC NaN squares). Use soft-radius `POINT` lights (`use_shadow = False`, low `specular_factor ~0.1–0.2`, high `diffuse_factor ~1.1–1.4`) strictly keyed `CONSTANT` ON only during the close-up frame range.

## 5. Idempotent Delivery & Visual Proof
- Ship every environment/lighting overhaul as a **2×-verified idempotent script** accompanied by a side-by-side Before/After comparison sheet covering every shot camera.
