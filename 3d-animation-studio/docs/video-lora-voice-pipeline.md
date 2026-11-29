# Video, Keyframe, LoRA Dataset & Voice Canon Pipeline

## A. Character Identity Lock, Studio Pose Sheets & LoRA Datasets (`videographer`)
1. **Master Face Canon First (`#01–#04`):** Generate 4 neutral studio face/bust cards (`3/4`, `profile`, `front`, `expression`), inspect at full `1024×1024` via `read_file`, and freeze clean label-free `<char>-face-canon.jpg` (`#01`) and `<char>-face-profile-canon.jpg` (`#02`) into `canon-refs/`.
2. **Studio Pose Sheets (`16:9`, 4 poses/sheet):** Wire `#01` + `#02` + full outfit turnaround + neutral grey studio cyclorama reference to produce clean label-free acting sheets (diagnostics, motion/effort, subtle emotions) with zero extra limbs, zero diagram arrows, zero wide mascot grins.
3. **Clean-Architecture LoRA Datasets (`20` cards, `1024×1024`):** Wire `#01` + `#02` + outfit canon + clean matte environment ref across balanced lighting groups (Nocturnal, Golden, Cyan/Accent). Enforce zero dense floor spaghetti, zero cloned fence clutter, and 100% facial identity lock on a 5×4 contact sheet.
4. **Browser Safety:** Run browser-driven generation with calm human pacing (`~1.25s` between UI steps) and automatic `needs human` detection — stop immediately and notify the owner on any CAPTCHA, login, or anti-bot prompt.

## B. Zero-Music Hybrid Video Formula (`Blender EEVEE → Gemini Canon → LTX-2.5 22B`)
1. **Blender EEVEE RGB Layout:** Export cut-free `24 fps` EEVEE Next RGB clips (`8n+1` frame lengths, `16 spp`) + clean keyframe stills (`32 spp`) directly from the live master scene.
2. **Canon-Locked Start / Mid / End Keyframes:** Restyle keyframe stills using the character's canonical face + outfit refs (never wire noisy floor-pattern style sheets into character frames!). Inspect 1 hero frame side-by-side against canon before batching.
3. **Local 2-Stage `LTX-2.5 22B` + Layout IC-LoRA (`CFG = 1.0`):**
   - Stage 1 (`320×576` loose layout `0.36`, LoRA `0.72`) → Stage 2 (`640×1152` pure base Pixar refinement + native `48 kHz` audio).
   - **Sharp Wide-Shot Faces:** Wire a mid-clip keyframe at a frame index strictly divisible by `8` (`frame_idx = 8n`, e.g. `56` or `72`).
   - **Zero Tail Ghosting:** Set `end_strength = 0.0` (Start-only) on subtle push-ins or calm holds.
   - **Zero-Music Audio Rule:** Never write `music`, `score`, `soundtrack`, or `NO music` in `CFG=1.0` prompts. Describe only raw dry documentary field-recording foley (footsteps, hydraulic hiss, servo whir, crisp clicks, distant low transformer hum).
4. **Zoomed Video QA:** Run automated `2.5×` zoomed face crops + last-5-frame tail-ghosting strips on every clip before stitching (`-14 LUFS` master).

## C. Locked Character Voice Canon & Anti-Slop Dialogue (`sound_director`)
1. **Anti-Slop Script Compression:** Cut 30–40% of filler words. Real crew speak in short, practical, understated fragments while doing physical tasks — zero trailer speeches, zero catchphrases, distinct speech rhythm per character.
2. **Local Voice Auditions (`Qwen3-TTS-12Hz-1.7B-VoiceDesign`):**
   - Generate 3 distinct, grounded voice candidates per speaking character (`6–9s` dry close-mic takes) + restrained procedural non-verbal telemetry/servo palettes for drones.
   - Present candidates side-by-side for owner pick; discard rejected takes cleanly.
3. **Permanent Voice Lock & Lip-Sync:**
   - Freeze each chosen WAV into `voice-canon/<char>-voice-canon.wav`.
   - Synthesize all episode lines (including cross-lingual dubs if needed) via **`Qwen3-TTS-12Hz-1.7B-Base` zero-shot `generate_voice_clone`** referencing that exact frozen WAV so actor timbre never drifts across shots or episodes.
   - Condition LTX-2.5 via **`LTXVAudioVAEEncode`** (Audio-to-Video lip-sync) or cleanly mix locked dialogue stems over dry LTX foley at `-14 LUFS`.
