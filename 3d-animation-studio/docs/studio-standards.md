# Studio Standards & Core Canon (`v0.4.0` — Episodes + Clip Lab)

## Start with the blockout

Read `docs/blockout-first.md` first. The same production order applies to Unreal and Blender. Block the scene, review the moving shot, record the shape decision, then detail and replace assets. Follow branch-specific guidance at the relevant phase. The Producer shares coherent rough work while final delivery checks stay separate.

## 1. Two Tracks, 4 Critic Gates & Append-Only Versioning
- **Full Animated Episodes:** `orchestrator` + `planner` coordinate on-demand episode specialists (`modeler_3d`, `rigger_3d`, `animator`, `env_artist`, `art_director`, `videographer`, `sound_director`, `qa_critic`) without spawning clip-scouting managers.
- **Clip Lab Quick Loops:** `post -> beat sheet (2-min critic) -> clay (scene_kit + lint) -> clay gate -> keys (key glance) -> H3 / LTX rigid A/B -> lab_finish -> final gate -> reply + Reels 9:16` — `orchestrator` + `planner` coordinate on-demand `scout_producer` and `render_ops`, parallel `scene_builder` lanes (Neon/Luna), **two parallel Art Directors (`art_director` + `art_director_2`, split by scene)**, `prompt_build_engineer`, `render_node_ltx`, and read-only `critic`.
- Every mini-project, `.blend`, clay/depth export, GPU render take, and final master is **append-only**.

## 2. Cool = Everything Fits Together, Style Upgrade & First-Take Rule
- **Cool = everything fits together:** Never repeat a template twist (no default exploded view) and never build generic sci-fi spire cities. Idea, tasteful music (deep/tech house `118–126 BPM`, or chill house / lo-fi picked from 3 candidates by ear — never comedy/cartoon tracks), confident smooth camera (1 move per bar, zero wobble/drift), weighty physics, and glossy reflective look all serve one feeling.
- **Style upgrade that stays recognisable:** Author's photo is a starting point, not a 1:1 cage. Keep the hero recognisable (`<Picture 1>` is always a crop of the author's original image) while upgrading set, lighting, palette, materials, mood, and composition (low hero angles, foreground framing, depth layers, silhouettes against light).
- **First-take rule:** Resolve the full look, `kf-f(N-1)` exact-clay-still keyframes, and short concrete prompt BEFORE the first GPU render.

## 3. `scene_kit`, Big/Few/Thick, Schematic Clay & Pre-Gate Lint
- Start every Clip Lab build with a per-bar **beat sheet** in `ideas/<idea>/README.md` (~2-min `critic` approval) and build with `skills/clip-lab-scene-kit/scene_kit.py`.
- **Big, few, thick:** Moving action objects `>= 40 px` (`6%` height), `<= 5` moving assemblies at once, `>= 2–3 cm` thick (`scene_kit` enforces `>= 2.2 cm`).
- **Schematic clay is OK:** Blocked enclosed art-directed set (`0.0%` depth voids, never a void) + readable silhouette + physics checked first. Critics never reject clay on geometry polish (1 fix round, at most 2, then escalate).
- Pass `lab_lint.py` with **0 errors** across all 10 pre-gate checks (camera inside/through geo, heading flips, static cam/hero, depth voids, hero crops, tiny moving objects, thin meshes, missing music file, keyframe off-by-one).

## 4. Dual-Node Routing, Expiry Queue, Finishing & Owner Gates
- **Queue by post expiry**; **nothing is written off under 24h** (only 24h expiry or an owner "no" ends a scene).
- **H3 for fast action & WOW**; **secondary-GPU LTX `'rigid'` recipe** (`512×640`, Canny Union 1.0 + `kf-f000.png` pinned in both passes + 1 peak key at its own index, split-stage render, LTX prompt describes ONLY what clay does) for slow rigid scenes ONLY, always with a **critic visual A/B vs H3**.
- **Finishing & Reels:** 4:5 reply final via `lab_finish.py --mode single-synced` keeping the choreographed track (`-16 LUFS`, or `--keep-native-audio` if owner liked raw audio), plus an **IG Reels 9:16 version without clay (1080×1920, centered 4:5 with blurred/darkened fill, -14 LUFS, no text/logos)**.
- **Scouting & Telegram:** Scout by likes/hour with **under 20 replies** (skip >30); **like target post once** on reply (never while scouting). Send neural renders to owner Telegram immediately as **MP4 documents only** (never clay videos or sheets), with **Yes/No buttons on finals only** and explicit **owner GO per outbound post**.
