# Video, Keyframe, LoRA Dataset & Voice Canon Pipeline

## A. Character Identity Lock, Studio Pose Sheets & LoRA Datasets (`videographer` / `art_director`)
1. **Master Face Canon First (`#01–#04`):** Generate 4 neutral studio face/bust cards (`3/4`, `profile`, `front`, `expression`), inspect at full `1024×1024`, and freeze clean label-free `<char>-face-canon.jpg` (`#01`) and `<char>-face-profile-canon.jpg` (`#02`) into `canon-refs/`.
2. **Studio Pose Sheets (`16:9`, 4 poses/sheet):** Wire `#01` + `#02` + full outfit turnaround + neutral grey studio cyclorama reference to produce clean label-free acting sheets (diagnostics, motion/effort, subtle emotions) with zero extra limbs, zero diagram arrows, zero wide mascot grins.
3. **Clean-Architecture LoRA Datasets (`20` cards, `1024×1024`):** Wire `#01` + `#02` + outfit canon + clean matte environment ref across balanced lighting groups (Nocturnal, Golden, Cyan/Accent). Enforce zero dense floor spaghetti, zero cloned fence clutter, and 100% facial identity lock on a 5×4 contact sheet.
4. **Browser Safety:** Run browser-driven generation with calm human pacing (`~1.25s` between UI steps) and automatic `needs human` detection — stop immediately and notify the owner on any CAPTCHA, login, or anti-bot prompt.

## B. Hybrid Neural Video Pipeline (`Blender Clay/EEVEE → Exact Keyframes → H3 Ref2VA / LTX-2.5 Rigid`)
1. **Blender Cut-Free Layout + Depth (`24 fps`):**
   - Export cut-free `24 fps` Workbench clay (or EEVEE Next RGB) + calibrated 16-bit Z depth passes (`8n+1` frame lengths) directly from the live master scene.
   - Pass all `lab_lint` checks (`0` errors) and Critic clay gate BEFORE queueing any GPU render.
2. **Exact-Index Canon-Locked Keyframes (`kf-f(N-1)`):**
   - Resolve the full visual look BEFORE the first GPU render (first-take rule).
   - Every styled keyframe is generated from the **exact clay/layout still** at that frame index (`clay/N.png` -> `kf-f(N-1).png`, zero off-by-one) plus character/hero canon refs (for Clip Lab, Picture 1 is always a clean crop of the author's original image; never chain styled keys off each other).
   - Inspect 1 hero keyframe side-by-side against canon before batching.
3. **Engine Split — Fast Action vs Slow Rigid (`CFG = 1.0`, Positive-Only Prompts):**
   - **Primary (`MiniMax H3 Ref2VA` — default for character acting, fast action, deformation, multi-beat WOW):** Anchor keyframes strictly at their own exact frame indices (`f000`, plus peak/mid key at exact `fK`), calibrated Union depth control, positive-only 3-block concrete prompt, empty `ref_audios` on silent/music shots, zero music words in prompt.
   - **Secondary GPU (`LTX-2.5` Rigid Recipe — ONLY for slow rigid architectural/mechanical scenes):** `Canny` Union `1.0` + approved `kf-f000` pinned in both passes + `1` approved peak key at its own exact index, split-stage render to save RAM, short clay-only prompt describing strictly what the clay does, and mandatory Critic visual A/B against H3 before delivery. Never stack LTX restyle on top of H3.
   - **Wide-Shot Sharpness & Tail Cleanliness:** When using LTX-2.5 on episode shots, place mid-clip keyframes at frame indices divisible by `8` (`frame_idx = 8n`) and use `end_strength = 0.0` (Start-only) on subtle push-ins or calm holds to prevent tail ghosting.
4. **Dry Documentary Foley vs Beat-Synced Music:**
   - Never write `music`, `score`, `soundtrack`, or `NO music` in `CFG = 1.0` neural video prompts. Describe only physical dry foley (footsteps, servo whir, hydraulic hiss, crisp clicks, ambient hum).
   - For Clip Lab loops, finish via `lab_finish.py --mode single-synced` keeping the choreographed track (`-16 LUFS`, `<= -1.5 dBTP`) — or `--keep-native-audio` when the owner liked the raw render's native audio — plus an IG Reels `9:16` no-clay export (`1080×1920`, `-14 LUFS`).
5. **Zoomed Video QA:** Run automated `2.5×` zoomed face crops + last-5-frame tail-ghosting strips on episode shots before final assembly (`-14 LUFS` master).

## C. Locked Character Voice Canon & Anti-Slop Dialogue (`sound_director`)
1. **Anti-Slop Script Compression:** Cut 30–40% of filler words. Real crew speak in short, practical, understated fragments while doing physical tasks — zero trailer speeches, zero catchphrases, distinct speech rhythm per character.
2. **Local Voice Auditions (`Qwen3-TTS-12Hz-1.7B-VoiceDesign`):**
   - Generate 3 distinct, grounded voice candidates per speaking character (`6–9s` dry close-mic takes) + restrained procedural non-verbal telemetry/servo palettes for drones.
   - Present candidates side-by-side for owner pick; discard rejected takes cleanly.
3. **Permanent Voice Lock & Lip-Sync:**
   - Freeze each chosen WAV into `voice-canon/<char>-voice-canon.wav`.
   - Synthesize all episode lines (including cross-lingual dubs if needed) via **`Qwen3-TTS-12Hz-1.7B-Base` zero-shot `generate_voice_clone`** referencing that exact frozen WAV so actor timbre never drifts across shots or episodes.
   - Verify spoken lines via ASR round-trip, then drive lip-sync via **`MiniMaxH3AddGuide`** (for H3 talking shots) or **`LTXVAudioVAEEncode`** (for LTX shots), mixing locked dialogue stems cleanly over dry foley at `-14 LUFS`.
4. **Tasteful Music Selection (When a Shot Uses Music):** Audition 3 cool, tasteful candidates by ear (deep/tech house `118–126 BPM` for punchy energy; chill house or lo-fi for calm scenes — never comedy or cartoon library tracks) and align the drop to the WOW frame on a locked beat grid.
