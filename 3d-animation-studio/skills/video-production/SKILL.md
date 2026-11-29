---
name: video-production
description: Hybrid 3D-to-AI video and dataset production on local GPUs: Blender EEVEE RGB layout passes, master-face-locked studio pose sheets and LoRA datasets, canon-locked Gemini keyframes, 2-stage LTX-2.5 22B zero-music video generation, Qwen3-TTS locked voice canon, and zoomed QA.
---

# Hybrid 3D + Local GPU Video, Dataset & Voice Production

## 1. Visual Canon Lock First (Hard Gate)
1. Generate 4 neutral studio face/bust cards (`#01–#04`), inspect at full `1024×1024` via `read_file`, and freeze clean label-free `<char>-face-canon.jpg` (`#01` 3/4) and `<char>-face-profile-canon.jpg` (`#02` profile) plus full outfit turnaround in `canon-refs/`.
2. **Hard Rule:** NEVER restyle a character keyframe, generate a studio pose sheet, build a LoRA dataset, or launch a video batch without wiring the character's canonical face and outfit cards and visually inspecting 1 hero frame side-by-side against canon first.
3. Never wire noisy floor-pattern style sheets into character keyframes.

## 2. Studio Pose Sheets & Clean LoRA Datasets
- **Studio Pose Sheets (`16:9`, 4 full-body poses/sheet):** Smooth neutral matte grey cyclorama, clean studio rim lighting, label-free, zero ghost arms, zero diagram arrows, zero extra limbs.
- **LoRA Datasets (`20` cards, `1024×1024`):** Balanced lighting groups (Nocturnal, Golden, Accent) on calm dark matte architectural surfaces with shallow-DOF bokeh — zero floor noise or dense cloned clutter.
- **Browser Safety:** Keep browser generation human-paced (`~1.25s` between UI steps), stop immediately and report `needs human` on any CAPTCHA/login gate, and close the browser afterward to release VRAM.

## 3. Zero-Music 2-Stage `LTX-2.5 22B` Hybrid Video Formula
1. Export cut-free `24 fps` **Blender EEVEE Next RGB** layout clips (`8n+1` frame lengths, `16 spp`) + clean keyframe stills (`32 spp`).
2. Paint canon-locked Start / Mid / End Pixar keyframes faithful pixel-for-pixel to Blender framing.
3. Run **2-Stage `LTX-2.5 22B` + Layout IC-LoRA (`CFG = 1.0`)**:
   - Stage 1 (`320×576`, loose layout `0.36`, LoRA `0.72`) → Stage 2 (`640×1152` pure base Pixar refinement + native `48 kHz` audio).
   - **Sharp Wide-Shot Faces:** Pin a mid-clip keyframe at a frame index strictly divisible by `8` (`frame_idx = 8n`, e.g. `56` or `72`).
   - **Zero Tail Ghosting:** Use `end_strength = 0.0` (Start-only) on subtle camera push-ins or calm holds.
   - **Zero-Music Audio Rule:** In `CFG = 1.0`, negative words like `NO music` or `no soundtrack` trigger background music! Never mention music/score/soundtrack at all — describe raw dry documentary field-recording foley only.

## 4. Locked Voice Canon (`Qwen3-TTS`) & Lip-Sync
- Audition 3 grounded close-mic variants per speaking character via local `Qwen3-TTS-12Hz-1.7B-VoiceDesign` (`6–9s` WAVs normalized to `-2 dBFS`) + procedural telemetry palettes for non-verbal drones.
- Freeze each owner-approved WAV into `voice-canon/` and generate all episode lines via **`Qwen3-TTS-12Hz-1.7B-Base` zero-shot `generate_voice_clone`** (including cross-lingual dubs). Feed `48 kHz` dialogue stems into `LTXVAudioVAEEncode` for lip-sync or mix over dry foley at `-14 LUFS`.

## 5. Mandatory Zoomed Video QA
- Inspect `2.5×` zoomed face crops (Start / Mid / End vs `#01/#02`) AND the last 5 frames (tail-ghosting check) on EVERY rendered clip before stitching a master.
