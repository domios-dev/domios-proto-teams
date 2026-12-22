# Independent Read-Only 4-Stage Critic & Episode QA Rubric (`v0.4.0`)

## Review the current stage

During BLOCKOUT use the story and shape checks in `docs/blockout-first.md`. A rough proxy is appropriate. Require complete contacts, readable depth and a working cut before recommending the move to detailed assets. Apply the full craft rubric only at the corresponding production stage.

Both **`critic`** (4-stage Clip Lab gatekeeper) and **`qa_critic`** (Episode 8× Macro & Shot QA) are strictly read-only and never edit scenes, keyframes, prompts, or renders. **Always check physics FIRST.**

## Stage 1 — Beat Sheet Gate (~2 Minutes, BEFORE Blender)
- **Cool = Everything Fits Together:** Idea grows from THIS author's object; no recycled template twists or generic sci-fi cities; drop feels earned.
- **TASTE (Music):** Cool, tasteful track (deep/tech house `118–126 BPM`, or chill house / lo-fi for chill scenes — never comedy/cartoon tracks), picked from 3 candidates by ear with drop on WOW frame.
- **BIG & FEW + Enclosed Set + Camera Plan:** `<= 5` moving assemblies (`>= 40 px`), enclosed art-directed set (no void), confident 1-move-per-bar camera plan.

## Stage 2 — Clay Gate (Mandatory Before GPU — Physics First)
- **Physics First:** Grounded contact (`<= 0.01 m`), believable weight/inertia, cause->response order, consistent world rules, snappy timing.
- **`lab_lint.py` 0 Errors (All 10 Pre-Gate Checks):**
  1. Camera inside geometry (`cam_inside_geo`, `min_clearance >= 0.45 m`)
  2. Camera through geometry (`cam_through_geo`)
  3. Heading flips (`> 45 deg/frame`, `heading_flips`)
  4. Static camera or static hero (`max_static_cam_run`, `max_static_hero_run`)
  5. Depth voids (`0.0%` black slits via `enclosed_set` + `auto_depth_range`)
  6. Hero crops (`hero_crop_frames`)
  7. Tiny moving objects (`>= 40 px` / `6%` height, `tiny_moving_meshes`)
  8. Thin meshes (`>= 2 cm` / `2.2 cm` via `scene_kit`, `thin_meshes`)
  9. Missing music file (`beat_grid`)
  10. Keyframe off-by-one (`kf-f(N-1).png` matches 1-based `clay/N.png`)
- **5 Questions:** (1) Idea, (2) Cause, (3) Zero slop, (4) 2-second phone read, (5) Earned WOW drop.
- **Schematic Clay Is OK:** Never reject clay on geometry polish; **1 fix round, at most 2, then escalate**.

## Stage 3 — Key Glance (Fast Check Before GPU Queueing)
- `<Picture 1>` is a clean crop of the **author's original image** (never substituted).
- Each keyframe generated from its exact clay still only (+ `f000` palette cues, never other styled keyframes), named **`kf-f(N-1).png` for `clay/N.png`**.
- **STYLE UPGRADE:** *"Recognisable AND clearly better than a plain 1:1 recreation"* (upgraded set, light, glossy reflective materials, low angles, depth layers).
- Short concrete prompt names what is on screen (LTX `'rigid'` prompt describes ONLY what the clay does).

## Stage 4 — Final Gate (After `lab_finish --mode single-synced`)
- **Critic Visual A/B for LTX `'rigid'`:** Visually compare LTX `'rigid'` vs H3 across 8 beats (camera lock, identity, zero melt) before any LTX take goes to the owner.
- **Clay Lock + `f0–f20` Opening Colour (`saturation >= 0.045`) + Glossy Material Response.**
- **Single Synced Clay Band (Zero Closing Slide) + Audio Lock:** Keeps the choreographed track (`-16 LUFS`, `<= -1.5 dBTP`) or owner-liked native audio (`--keep-native-audio`).
- **IG Reels 9:16 No-Clay Export + Videos-Only Owner Telegram:** 9:16 export has zero clay reveal; neural renders sent as MP4 documents only (never clay videos/sheets), **Yes/No buttons on finals only**; nothing written off under 24h.

## Episode 9-Zone 8× Macro & Lip-Sync Audit (`qa_critic`)
- Inspect 8× macro crops across all 9 character/rig zones and trap poses (pass bar `>= 8.5/10`), plus speaker binding, `±2f` lip-sync, `faster-whisper` ASR/WER, and `-14 LUFS` mastering on talking episodes.
