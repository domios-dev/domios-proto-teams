---
name: video-production
description: Dual-node local GPU video production — MiniMax H3 for fast action & WOW scenes, LTX-2.5 rigid recipe (Canny Union 1.0 + f000 pinned in both passes + 1 peak key, split-stage, critic visual A/B, clay-only prompt) for slow rigid scenes, first-take look resolution, kf-f(N-1) indexing, lab_finish single-synced, and IG Reels 9:16 no-clay delivery.
---

# Dual-Node Local GPU Video Production (`v0.4.0`)

## 1. First-Take Rule, `<Picture 1>` & `kf-f(N-1)` Keyframes
- Resolve the full look (original author photo crop `<Picture 1>`, exact-clay-still keyframes, glossy material response, lighting, short concrete prompt) **before the first GPU render**.
- Name keyframes strictly **`kf-f(N-1).png` for 1-based `clay/N.png`** (`clay/0001.png -> kf-f000.png`). Generate each keyframe ONLY from its target clay still (+ `f000` for palette/material cues, never other styled keyframes).

## 2. Primary MiniMax H3 (Fast Action) vs secondary-node LTX `'rigid'` (Slow Rigid Only)
- **Clay Gate + Key Glance First:** Never run a GPU render before `critic` approves both Clay Gate (physics first + `lab_lint` 0 errors) and Key Glance.
- **Primary MiniMax H3 Ref2VA:** Always handles **fast action, deformation, multi-part motion, and big WOW scenes**. One GPU job at a time via `lab_runner.py`, fixed sampler (`SigmaShift 12/3`, CFG 1.0, `res_multistep` / `simple`, 20 steps), Union `0.28–0.32` (up to `0.36`), short concrete positive-only 3-block prompt, empty `ref_audios`, zero `music` wording.
- **Secondary GPU Node — LTX-2.5 `'rigid'` Recipe (`ltx_rigid`):**
  - Strictly for **slow, rigid scenes** (static/rigid objects, slow camera moves) — never for fast WOW action.
  - **Recipe:** `512×640`, **Canny Union `1.0`**, approved **`kf-f000.png` pinned in BOTH passes** + **one approved peak keyframe at its own exact index**, **split-stage render to save RAM**, LUT chroma `>= 0.95`.
  - **Prompt:** Short concrete flowing paragraph describing **ONLY what the clay does** (zero H3 tags, zero invented actions).
  - **Critic Visual A/B Required:** Every LTX `'rigid'` output undergoes a `critic` visual A/B against H3 before owner delivery. **Never stack an LTX restyle pass on top of an H3 render.**

## 3. Finishing, Audio, Reels 9:16 & Owner Telegram Updates
- Audit raw renders with `lab_lint --render` (`f0–f20` saturation `>= 0.045`).
- Finish 4:5 reply masters via `python <workspace>/lab_finish.py <run_dir> --mode single-synced [--music <track>]` (keep the choreographed track at `-16 LUFS`, or `--keep-native-audio` if the owner liked the raw's native audio).
- Export a clean **IG Reels `9:16` version without the clay reveal band (`1080×1920`, centered 4:5 with blurred/darkened fill, `-14 LUFS`, no text/logos)** alongside every approved final.
- Send finished neural renders to owner Telegram immediately as MP4 documents (labelled as intermediate); **clay videos and sheets never go to the owner**; **Yes/No buttons are on finals only**.
