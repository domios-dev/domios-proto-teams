# Animation Studio Standards (Baked & Permanent)

Every standard below was proven in real 3D + AI hybrid production. Do not regress.

## 1. Single-Integrator Sandbox Isolation
- Specialists write **only** inside their own sandbox (`work/<role>/`) and reusable idempotent scripts (`tools/`).
- Only the **Producer** backs up and lands scripts into the live master `.blend`, updates canonical manifests (`asset-manifest.json`, `geometry-manifest.json`, `voices-manifest.json`), and publishes review web releases.

## 2. Hard-Surface CAD vs. Split-Hero Hybrid Humanoids
- **Robots, drones, vehicles, props, architectural street kits & character armor/boots/headgear:** Build in pure Blender 4.5+ CAD (`bmesh` + Bevel/Subdiv + raycast zero-cavity verification). Mandatory geometry gate: `0` holes, `0` non-manifold edges, `0` n-gons, `0` internal cavities.
- **Organic Pixar-style humanoids:** Never build sculpted faces in pure Python `bmesh` and never splice cylinder arms onto low-res scans. Use the **Split-Hero AAA Local MIT Pipeline** (`docs/character-3d-pipeline.md`): `TRELLIS.2-4B` (`1536_cascade` Body + `1024_cascade` Hero Head) + separate layered pure-quad CAD armor/boots/5-finger gloves/headgear/cloth skirt + Cycles CUDA 4K/2K 5-map bake + `Make-It-Animatable v1` neural rigging.

## 3. EU-Legal Commercial Open-Weight Gate
- Approved MIT/Apache local weights: `TRELLIS.2-4B` (MIT), `Make-It-Animatable v1` (MIT), `UniRig` (MIT, non-humanoid backup), `Qwen3-TTS` (Apache-2.0), `LTX-2.5` (open weights per project license check).
- Disqualified: `Hunyuan3D-2.1` / `Hunyuan3D-2mv` / `TripoSG` (EU territory exclusions), `RigAnything` (non-commercial research only).

## 4. Independent Read-Only `qa_critic` Gate
- Full-body 3m previews conceal catastrophic close-up errors.
- Every humanoid model/rig, animation revision, environment overhaul and video batch MUST pass `6x–8x` macro visual inspection by `qa_critic` (`>= 8.5/10` per zone, `0` showstoppers) before promotion.

## 5. Character & World Visual Canon Gate
- Keep clean label-free canonical face (`#01` 3/4, `#02` profile) and full-body outfit cards in `canon-refs/`.
- Never batch-render keyframes, pose sheets, LoRA cards or video clips without wiring the character's canonical refs and visually checking 1 hero frame side-by-side against canon first.
- Keep worlds calm and architectural: wide matte surfaces, restrained emissive accents, decoupled asymmetric props — zero busy neon floor spaghetti or uniform clone-instancing.

## 6. Zero-Music Hybrid Video & Locked Voice Canon
- Never put negative music words (`NO music`, `no score`, `no soundtrack`) in `CFG=1.0` LTX-2.5 prompts — specify raw dry documentary field-recording foley only.
- Lock one canonical reference WAV per speaking character (`Qwen3-TTS` VoiceDesign → permanent zero-shot VoiceClone + `LTXVAudioVAEEncode` lip-sync) so voices never drift between shots or episodes.

## 7. Clean Interactive Review Surfaces
- Publish live interactive PBR `.glb` models with 4 embedded looping NLA clips (`00_Showcase`, `01_Idle`, `02_Walk/Roll`, `03_Action`, `export_optimize_animation_size=False`, `Sheen=0` on dark fabrics) directly into review galleries — never clutter galleries with rig-test MP4s or static deformation screenshots.

## 8. Human-Paced Browser Safety
- Any browser-driven generation runs at calm human pacing (`~1.25s` between actions) and stops immediately to notify the owner on any CAPTCHA, login or anti-bot gate.
