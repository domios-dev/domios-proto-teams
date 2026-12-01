---
name: clip-lab-prompting
description: Current Clip Lab prompting playbook for MiniMax H3 (3-block CFG 1.0, Picture 1 always original author image, exact clay-still keyframes named kf-f(N-1), short concrete style-upgrade prompts, f0-f20 colour audit) and LTX-2.5 rigid recipe (describes only what the clay does, Canny Union 1.0 + f000 pinned in both passes + 1 peak key) plus generalized accepted-prompts reference.
---

# Clip Lab Prompting Playbook (`v0.4.0`)

See [`accepted-prompts.md`](./accepted-prompts.md) in this skill directory for the generalized prompt SHAPE and 4 anonymized production examples.

## 1. Shared First-Take Prompting Rules
1. **Resolve the Look Before the First Render (First-Take Rule):** Lock `<Picture 1>`, styled keyframes, lighting, glossy material response, and a **short, concrete** prompt BEFORE the first GPU run.
2. **`<Picture 1>` Is Always the Author's Original Image:** Always wire a clean crop of the author's original post image as `<Picture 1>` — never a regenerated or reinterpreted substitute.
3. **Exact Clay Still Only & `kf-f(N-1)` Naming:** Generate each styled keyframe ONLY from its exact target clay still (plus `f000` for material/palette cues; never pass other styled keyframes as references, or the image model copies their crop and object positions). Name the keyframe **`kf-f(N-1).png` for 1-based `clay/N.png`** (`clay/0001.png -> kf-f000.png`, `clay/0095.png -> kf-f094.png`).
4. **Style Upgrade That Stays Recognisable:** Treat `<Picture 1>` as a starting point — keep the hero recognisable while upgrading set, lighting, palette, glossy reflective materials, mood, and composition (low hero angles, foreground framing, depth layers, silhouettes against light).
5. **Short, Concrete, Positive-Only Language (`CFG 1.0`):** Never use negations (`no`, `without`, `zero`, `unbadged`, `not monochrome`) or visual-seed traps (`shatters`, `lens flare`, `starburst`, `big cheerful grin`). Name exact materials, light sources, camera moves, and clay-backed causes (`trigger -> response -> settle`).
6. **Pre-Queue Alignment Check:** Before queueing GPU, verify that every ref and keyframe matches the clay framing and that the prompt names what is actually on screen.

## 2. MiniMax H3 Ref2VA (Fast Action & WOW Scenes)
Use H3 for **fast action, deformation, multi-part choreography, and big WOW motion**. Keep strictly three blocks (`subject_definitions`, `integrated_multimodal_description`, `overall_soundscape`), wire `<Picture 1>` = author original photo crop, `<Video 1>` = half-res clay proxy, any extra styled keyframes at their own exact indices, `ref_audios` empty, and **never write `music`, `score`, or `soundtrack`** anywhere in an H3 prompt.

```text
subject_definitions: <Picture 1> anchors [hero identity, silhouette, colours, distinguishing marks and recognisable landmarks]. [Any <Picture 2> keyframe look/material details.] Preserve hero proportions, counts and identity.

integrated_multimodal_description: At frame 0, show [full-colour opening with glossy reflective surfaces, upgraded art-directed set and motivated light]. <Video 1> defines the exact camera path, framing and motion timing. [Beat 1: contact/trigger and direction.] [Beat 2: causal response and earned drop payoff.] [Beat 3: weighty settle / clean landing.] The camera [one confident smooth move per bar] and lands on [specific view]. Materials are [concrete glossy/tactile finishes]. Lighting is [source, direction, temperature, mood].

overall_soundscape: [Only concrete dry diegetic sounds synchronized to visible actions; or quiet room tone.]
```

### Mandatory Opening-Colour Audit (`f0–f20`)
Run on every raw render before finishing:
```text
python <workspace>/lab_lint.py <idea>/job.json --render <idea>/runs/<run>/native.mp4
```
Mean HSV saturation `< 0.045` across `f0–f20` fails. Re-seed with prompt/Union fixed first, then refine frame-0 wording, then adjust Union. Never hide a grey opening behind the clay band.

## 3. LTX-2.5 `'rigid'` Recipe (Slow Rigid Scenes ONLY)
Use LTX ONLY for **slow, rigid scenes** (static/rigid objects, slow camera sweeps), ALWAYS paired with a **critic visual A/B against H3** (fast action goes to H3 only).
- **Strict `ltx_rigid` Contract:** `512×640`, **Canny Union `1.0`**, approved **`kf-f000.png` pinned in BOTH passes**, plus **exactly one approved peak keyframe at its own exact index** (`--keyframes kf-f000.png,<peak.png>`), executed as a **split-stage render to save RAM** (LUT chroma `>= 0.95`).
- **LTX Prompt Rule — Describe ONLY What the Clay Does:** Never pass H3's 3-block tags into LTX. Write one short, concrete 4–7 sentence chronological paragraph describing strictly what the clay geometry and camera actually do, with concrete materials and stable light from the pinned keyframes (no invented motion, no extra props, no trailer adjectives).

```text
The pinned opening keyframe shows [hero, recognisable landmarks, upgraded art-directed set and glossy materials]. [Stable motivated light source, direction and colour temperature]. Following the clay layout strictly, the camera [one smooth slow move per bar] toward/around [hero] and settles on [end framing]. [At the clay-timed trigger], [rigid object] [exact clay motion and direction] and settles cleanly. [Concrete surface reflections and restrained atmosphere]. [One coherent tactile finish matching both pinned keyframes].
```

## 4. Banned Phrases & Positive Replacements

| Avoid | Use instead |
|---|---|
| `no [object/effect]`, `without [effect]`, `zero [thing]` | Describe the clean wanted state directly ("bare matte charcoal floor with warm reflections"). |
| `unbadged`, `unbranded`, `without a logo` | "plain satin-metal body with a blank side panel." |
| `shatters`, `breaks into shards` | "opens into a continuous dark interior" or "separates into intact named metal panels." |
| `lens flare`, `starburst`, `rainbow flare` | "soft warm specular highlights along metallic edges; diffused key light." |
| `zero grey clay`, `not monochrome` | "saturated [named palette] glossy materials and warm light fill the frame from frame 0." |
| `cinematic`, `epic`, `stunning` alone | Name lens/angle, motivated light source, glossy materials, and one physical action. |
| `float`, `levitate`, `slowly drifts` (unsupported) | Name grounded physical cause and crisp timing ("tires compress, chassis rebounds and settles"). |
| `big cheerful grin`, `dramatic gasp`, `theatrical` | Restrained physical cues ("brief head tilt, subtle bounce settle"). |
| `music`, `score`, `soundtrack` (in H3) | Dry diegetic sounds of visible actions only, or quiet room tone. |
