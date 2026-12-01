---
name: h3-clay-pipeline
description: Local dual-node video production from fast Blender Workbench clay + Z depth — MiniMax H3 Ref2VA for fast action & WOW scenes, LTX-2.5 rigid recipe (Canny Union 1.0 + f000 pinned in both passes + 1 peak key, split-stage, critic visual A/B) for slow rigid scenes, first-take look resolution, Picture 1 original image, kf-f(N-1) indexing, lab_finish single-synced, native-audio option, and IG Reels 9:16 no-clay export.
---

# H3 Fast Action + LTX `'rigid'` Clay Pipeline (`v0.4.0`)

## 1. Fast Blender Workbench Clay + Z Depth (`scene_kit.py`)
- Build inside an enclosed art-directed set with `skills/clip-lab-scene-kit/scene_kit.py` (`BLENDER_WORKBENCH`, flat matte, shadows/AO off, `512×640`, `243` frames @ `24 fps`, `sk.auto_depth_range` -> `0.0%` black depth voids). Never use Cycles for clay.
- Pass `lab_lint.py` with **0 errors** across all 10 pre-gate checks (including `cam_inside_geo`, `cam_through_geo`, `heading_flips`, `tiny_moving_meshes >= 40 px`, `thin_meshes >= 2 cm`, missing music, and `kf-f(N-1)` off-by-one).

## 2. First-Take Rule, `<Picture 1>` & Keyframe Naming
- **First-Take Rule:** Resolve the complete visual look (refs, keyframes, glossy material response, lighting, short concrete prompt) BEFORE the first GPU render.
- **`<Picture 1>`:** Always a clean crop of the author's original post image — never a regenerated substitute.
- **Keyframes (`kf-f(N-1)`):** Generate each styled keyframe ONLY from its exact clay still (plus `f000` for palette/material cues; never other styled keyframes). Name `kf-f(N-1).png` for 1-based `clay/N.png` (`clay/0001.png -> kf-f000.png`).

## 3. Model Selection: H3 for Fast Action vs LTX `'rigid'` for Slow Rigid Scenes
- **MiniMax H3 Ref2VA (Primary GPU — Fast Action, Deformation & WOW Scenes):**
  - Run one GPU job at a time via `lab_runner.py` (`--reserve-vram 12 --cache-none --fast-disk`). Fixed sampler: `SigmaShift 12/3`, `BasicGuider` (`CFG 1.0`), `res_multistep` / `simple`, `20` steps, `denoise 1.0`. Use split conditioning (`Stage A -> POST /free -> Stage B`) for long multi-ref episode shots.
  - Union depth: `0.28–0.32` default on Clip Lab (up to `0.36` for fine mechanical parts), `0.55` on wide episode blocking, `none` on tight close-ups.
  - Strictly 3-block positive-only prompt (`subject_definitions`, `integrated_multimodal_description`, `overall_soundscape`), empty `ref_audios` on clips, zero `music` wording.
- **LTX-2.5 `'rigid'` Recipe (`ltx_rigid`, Secondary GPU Node — Slow Rigid Scenes ONLY):**
  - **Eligible scenes ONLY:** slow, rigid objects and slow camera sweeps (fast action & WOW motion go to H3 only).
  - **Strict `ltx_rigid` contract:** `512×640`, **Canny Union `1.0`**, approved **`kf-f000.png` pinned in BOTH passes** + **one approved peak keyframe at its own exact index** (`--keyframes kf-f000.png,<peak.png>`), **split-stage render to save RAM**, LUT chroma `>= 0.95`.
  - **Prompt rule:** One short concrete paragraph describing **ONLY what the clay does** (zero H3 tags, zero invented motion).
  - **Mandatory Critic Visual A/B:** LTX goes to the owner ONLY after a `critic` visual A/B vs H3 checking camera lock at 8 beats, object identity, and zero melt (numeric QC alone is insufficient). **Never stack an LTX restyle pass on top of an H3 render.**

## 4. Opening Colour Gate, `lab_finish`, Native Audio & IG Reels 9:16
- Run `python <workspace>/lab_lint.py <idea>/job.json --render <raw.mp4>`. Re-seed or re-render any `f0–f20` mean HSV saturation `< 0.045`.
- Finish 4:5 reply clips strictly via `python <workspace>/lab_finish.py <run_dir> --mode single-synced [--music <track>]` — ONE frame-synced diagonal clay band (~1–2 s, 0.6–0.8 s, zero closing clay slide).
- **Audio rule:** Always keep the exact choreographed track (`-16 LUFS`, `<= -1.5 dBTP`; never swap tracks at finish for variety). If the owner liked the raw render's native audio, preserve it via `--keep-native-audio`. (Talking episodes use `Qwen3-TTS` `MiniMaxH3AddGuide` stems at `frame_idx 0`, `-14 LUFS`.)
- **IG Reels 9:16 Version Without Clay:** Export a clean `9:16` (`1080×1920`) vertical Reels master **with NO clay reveal band** alongside every approved 4:5 reply final.
