---
name: clip-lab
description: Current canonical Clip Lab Style v2 recipe — beat sheet first with 2-minute critic approval, scene_kit, cool = everything fits together (no template twists), big/few/thick, schematic clay + style upgrade, first-take rule, Picture 1 original image, kf-f(N-1) naming, H3 fast action vs LTX rigid recipe, nothing written off under 24h, likes/hr with <20 replies, videos-only owner updates with Yes/No on finals, and IG Reels 9:16 no-clay version.
---

# Clip Lab — Current Canonical Recipe & Rules (`v0.4.0`)

> Append-only `<workspace>/clip-lab/` pipeline: **never delete or overwrite** a mini-project, `.blend`, clay pass, GPU run, or finished final.

## 1. End-to-End Flow & 4 Critic Checkpoints
`post -> beat sheet (2-min critic) -> clay (scene_kit + lint) -> clay gate -> keys (key glance) -> H3 / LTX rigid A/B -> lab_finish -> final gate -> reply + Reels 9:16`

## 2. Cool = Everything Fits Together (No Template Twists)
- Coolness is NOT a recycled gimmick (an exploded view, scale jump, or fly-through are tools, never default templates). It is how every element combines into one unmistakable feeling: an idea that grows out of **this author's object** and what it is for, music whose groove and drop carry that idea, a camera that dances with the beat, weighty characterful motion, light and materials that set a mood, and timing where everything lands together.
- **Never repeat a twist from earlier clips.** Find the one gesture that belongs to THIS object — what would it do if it came alive so its maker grins?
- **No generic sci-fi spire cities:** transformations must grow strictly out of the author's object's own parts, colours, and shapes.
- **Style upgrade that stays recognisable:** treat the author's photo as a **starting point**, not a 1:1 cage. Keep the hero immediately recognisable while upgrading set, light, palette, materials, mood, and composition (low hero angles, foreground framing, depth layers, silhouettes against light) through the keyframes and short concrete prompt while Blender stays cleanly blocked. Gate asks: **"recognisable and better than a plain recreation"**, not 1:1.

## 3. Scouting, Velocity, Replies & Liking Rules (Binding)
- **Platforms & Freshness:** Threads and X only; source posts **must be under 24 hours old**.
- **Likes Per Hour + Under 20 Replies:** Rank fresh candidates by **likes per hour (`likes / age_hours`)** combined with author reach, targeting posts with **under 20 replies** (skip >30 replies so our reply is never buried). The hottest rising post is PRIORITY and jumps the build queue.
- **Nothing Written Off Under 24h:** While a post is under 24 hours old, never archive a scene for failing — fix the refs, clay, or prompt and re-render. Only the 24h expiry or an explicit owner "no" ends a scene.
- **Like the Target Post Once:** When publishing an owner-approved reply, also **like the exact target post once**. Scouts NEVER like posts while scouting.
- **Hard Skips:** No people; skip rocks, asteroids, abstract shapes, static props without a hook, and text-only cards.

## 4. Beat Sheet First, `scene_kit`, Big/Few/Thick & Schematic Clay
1. **Beat Sheet First (~2-Minute Critic Approval):** Before opening Blender, write the per-bar beat sheet in `ideas/<idea>/README.md` (frames, hero action, physics, camera shot size/angle/lens/move, music moment, enclosed set list, cast) using `clip-lab-scene-kit/beat-sheet-template.md` and get fast `critic` approval (~2 min).
2. **Tasteful Music First (3 Candidates by Ear):** Choose cool, tasteful music (**deep house or tech-house 118–126 BPM**, or **chill house / lo-fi** for chill scenes — **NEVER comedy or cartoon library tracks**). Pick from **3 candidates by ear** with the drop on the WOW frame, then lock the beat grid via `scene_kit.beat_grid(...)` BEFORE animating.
3. **Big, Few, Thick:** Action objects must be at least **6% of frame height (`>= 40 px` at `512×640`)** while moving, with **at most ~5 key moving assemblies** at once. Zero paper-thin planes: every mesh is **>= 2–3 cm thick** with bevels (`scene_kit.py` enforces `>= 2.2 cm`).
4. **Schematic Clay + Blocked Enclosed Set:** Clay may be **SCHEMATIC (boxing/primitives)** built with `scene_kit.py` (`BLENDER_WORKBENCH`, flat matte, no shadows/AO, `512×640`, `243` frames @ `24 fps`, never Cycles) inside an **enclosed art-directed set** (`sk.enclosed_set` + `sk.auto_depth_range` -> `0.0%` black depth voids, never a bare void). One continuous eased Catmull–Rom camera (`sk.cam_path`), one move per bar, zero wobble or drift.
5. **Pre-Gate Lint (`0` Errors Mandatory):** Run `lab_lint.py` before Clay Gate — checks camera inside/through geometry, heading flips (`>45 deg/f`), static camera or hero, depth voids, hero crops, tiny moving objects (`< 40 px`), thin meshes (`< 2 cm`), missing music files, and keyframe off-by-one.
6. **Critics Never Reject Clay on Geometry Polish:** Physics is checked FIRST; allow **1 fix round, at most 2, then escalate**.

## 5. First-Take Rule, `<Picture 1>` & Keyframe Indexing
- **First-Take Rule:** Resolve the full visual look (source ref, styled keyframes, materials, lighting, and short concrete prompt) **BEFORE the first GPU render** so takes land cleanly on the first try instead of blind test runs.
- **`<Picture 1>` Is Always the Author's Original Image:** Always wire a clean crop of the author's original post image as `<Picture 1>` — never a regenerated or reinterpreted version.
- **Exact Clay Still & `kf-f(N-1)` Naming:** Generate each keyframe ONLY from its exact target clay still (plus `f000` for material/palette cues — never pass other styled keyframes as refs). Because Blender PNGs are 1-based (`clay/0001.png`..`clay/0243.png`) while model indices are 0-based (`f000`..`f242`), **name the keyframe `kf-f(N-1).png` for `clay/N.png`** (e.g. `clay/0001.png -> kf-f000.png`, `clay/0095.png -> kf-f094.png`). `lab_lint.py` verifies every `kf-fNNN.png` matches `clay/{NNN+1:04d}.png` better than its `±1` neighbors.

## 6. Dual-Node Rendering: H3 Fast Action vs LTX `'rigid'` Recipe
- **Primary MiniMax H3 Ref2VA:** Always use H3 for **fast action, deformation, multi-part choreography, and big WOW motion**. Default Union depth `0.28–0.32` (up to `0.36` for fine mechanical parts), positive-only short concrete 3-block prompt (`CFG 1.0`), `ref_audios` empty, zero `music` wording.
- **Secondary GPU Node — LTX `'rigid'` Recipe (`ltx_rigid`):** Use ONLY for **slow, rigid scenes** (static/rigid objects, slow camera moves), ALWAYS evaluated via a **critic visual A/B against H3** (numeric QC alone misses melt and camera drift). Strict recipe: `512×640`, **Canny Union `1.0`** + approved **`kf-f000.png` pinned in BOTH passes** + **one approved peak keyframe at its own exact index**, **split-stage render to save RAM**, LUT chroma floor `>= 0.95`. **The LTX prompt describes ONLY what the clay does.** Never stack LTX restyle on top of H3.

## 7. Finishing, Audio, Reels 9:16 & Owner Telegram Rules
- **Single Synced Clay Band (`lab_finish`):** Finish the 4:5 reply master strictly via `python <workspace>/lab_finish.py <run_dir> --mode single-synced [--music <track>]` — ONE frame-synced diagonal clay band (~1–2 s, 0.6–0.8 s, zero closing clay slide) after passing `lab_lint --render` (`f0–f20` saturation `>= 0.045`).
- **Keep the Choreographed Track — Or Approved Native Audio:** Always keep the exact music track the clay was choreographed to (`-16 LUFS`, `<= -1.5 dBTP`, never swap tracks at finish for variety). If the owner liked the raw render's native audio, keep it verbatim via `--keep-native-audio`.
- **IG Reels 9:16 Version Without Clay:** Export a clean `9:16` (`1080×1920`) Instagram Reels version **with NO clay reveal band** alongside the 4:5 reply final.
- **Owner Telegram Updates — Videos Only, Yes/No on Finals Only:** Send every finished neural render immediately as an MP4 document (`--type document`, labelled as intermediate with status); **clay videos and contact sheets never go to the owner**. Attach **Yes/No approval buttons on finals only**.
- **Explicit Owner GO Per Outbound Post:** Ship one reply containing the clip + project link, plus like the exact target post once.
