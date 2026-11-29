---
name: blender-3d
description: Headless and live Blender 4.5+ production modeling, CAD bmesh hard-surface geometry, local EU-legal image-to-3D reconstruction (TRELLIS.2), pure-quad retopology, Cycles CUDA PBR baking, and clean glTF/GLB packaging.
---

# Blender & Local 3D Production

## 1. Hard-Surface CAD vs. Organic Split-Hero
- **Robots, drones, vehicles, props, modular world kits & character armor/boots/headgear:** Model directly in pure Blender `bmesh` + Bevel/Subdiv + Smooth/Auto-Smooth shading.
  - Mandatory mesh gate: **`0` boundary holes, `0` non-manifold edges, `0` n-gons, `0` internal cavities** (raycast-verified).
  - Never splice raw cylinder limbs onto organic scans (causes toy-like seam gaps).
- **Stylized organic humanoids:** Use the **Blueprint-Locked Likeness MIT Pipeline** (`TRELLIS.2-4B` `1536_cascade` Body + `1024_cascade` dedicated Hero Bust). Align the symmetrized 1M Hero Bust as a locked 3D Blueprint so `modeler_3d` fits headgear, `+15°` 3/4-visible LED earpods, flat-tapered inlaid chin-straps, open collars, and sculpted pauldrons 1:1 (proven via a 2×4 identical-camera overlay), while `rigger_3d` snaps the clean quad face, calm-alert almond eyelids, and real 3D sculpted brows directly onto the bust.
- **Avoid the Frankenstein Grafting Trap:** Never leave butchered scan armor, belts, collars, or skull ridges underneath replacement CAD parts, and never apply binary pixel-threshold masks to skin/fabric albedo. Replace mangled garments with unified pure-quad tailored meshes using **centered spherical deltoid shoulder domes** (`0` `OVERHEAD_145` armpit flaps), stop trousers cleanly inside boot shafts (`0` `+22°` rear heel poke-through), and smooth cranium crowns (`AO >= 0.96`).

## 2. Retopology, Baking & Shader Hygiene
- **Pre-weld `xatlas` UV-seam slits (`dist = 0.0015m`) BEFORE `VOXEL REMESH`** so thin cloth and edges never turn into Swiss-cheese tunnel holes.
- Avoid `DECIMATE` on deforming hero meshes (creates needle triangles); use clean uniform pure-quad retopology with concentric edge loops around eyelids, mouth, shoulders, elbows, hips, and knees.
- **Hybrid Cycles CUDA Look-Dev Bake:** Project `16-bit` raw Tangent Normal + AO (`Selected-to-Active`) from the 1M `TRELLIS.2` body onto clean pure-quad garments (organic folds over fine micro-canvas weave), while protecting CAD metal/boots/hands with anisotropic brushed satin metal & pebbled leather.
- **glTF / Three.js Color Fidelity:** Set **`Sheen Weight = 0.0`** on dark fabrics, keep dark matte skin at `Roughness 0.66–0.84` / `Specular IOR ~0.22` (`Subsurface = 0.0` in EEVEE to prevent blur), and use real dedicated **Emission** shaders (`Strength >= 4.0–5.0`) on glowing accents.

## 3. Clean Automation & Spatial Checks
- Author every scene build or upgrade as a **2×-verified idempotent Python script** (`--background ... --python ... -- --save`).
- Before rendering long animations, run fast script checks for exact world bounding boxes, ground contact (`Z = 0.000` / exact deck height), camera framing, and prop clearances, plus 2-second multi-frame contact strips.
- Never overwrite a live master `.blend` from a worker sandbox; deliver standalone `.blend`/`.glb` assets and idempotent integration scripts for the Producer to land after backup.
