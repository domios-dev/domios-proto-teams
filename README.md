# Domios prototype teams

Experimental agent teams for [Domios](https://domios.dev), packaged with the open [Agentic Team Protocol (ATP)](https://github.com/domios-dev/agentic-team-protocol).

These teams come from real day-to-day work. They are useful, but not yet hardened like the [official teams](https://github.com/domios-dev/domios-teams). Expect rough edges, and tell us what breaks.

## Media team (`rollacode/media-team`)

![Media team: posts, variants and dashboard](assets/media-team-hero.png)

A content team for any product. You say "start". It looks at your project, uses whichever social accounts you already have (even just one), and:

- **builds you a local catalog and dashboard:** every post, its state and live counters, followers and views gained per channel, top posts, and site traffic if you have analytics;
- **plans posts a few days ahead,** with **5 variants per post**, each a different angle. You compare them side by side, tell the producer which one to use, and reject the rest;
- **writes posts grounded in something real:** an event, a hard number or a step-by-step fix. Never generic thought leadership;
- **collects metrics on a schedule, read-only,** scripted first with an agent as fallback. Every number is checked against the raw data before anyone sees it, and unknown values stay hidden instead of showing as 0;
- **makes covers and short clips** from your real product UI.

You publish. Nothing goes public without your OK, and there is no paid spend.

| | |
|---|---|
| ![Dashboard](assets/media-team-dashboard.png) | ![Variants](assets/media-team-variants.png) |

### Who is on the team

| Role | Kind | What it does |
|---|---|---|
| Producer | manager | Owns the plan, every post's text and the final word on every number |
| Design lead | manager | Visual direction, numbered specs, live look verdicts |
| Engineering lead | manager | Data contracts, collectors, storage integrity, the app backend |
| writer, analyst, collector, data_engineer, implementer, reviewer, video_editor | workers | Started on demand for bounded tasks |

The docs the agents read live in [`media-team/docs/`](media-team/docs). They are general and not tied to one product:

- `content-playbook.md`: the weekly loop, the content formula, variants and owner gates;
- `catalog-app.md`: building the local catalog and dashboard from an empty folder;
- `catalog-ui.md`: how the catalog looks and behaves;
- `metrics-pipeline.md`: channels, append-only snapshots, baselines and honest comparisons;
- `design-review.md`, `video-pipeline.md` and `engineering-contracts.md`.

## 3D Animation Studio (`rollacode/3d-animation-studio`)

An end-to-end 3D animated film and character production team built for local Blender 4.5+ and GPU workflows (RTX-class hardware, EU-legal MIT/Apache weights). One **Producer** starts with the team, learns your story/cast/hardware, and brings in specialists on demand:

- **builds Pixar-grade hard-surface robots, props and modular environments** in pure Blender `bmesh` CAD (`0` holes, `0` non-manifold edges, `0` n-gons, raycast-verified `0` internal cavities);
- **produces blueprint-locked stylized 3D humanoids locally:** pairs `TRELLIS.2` (`1536` body + `1024` hero bust) as a locked 3D blueprint with pure-quad CAD garments/headgear/armor, `Make-It-Animatable v1` symmetrical rigging, `Cycles CUDA` 16-bit `Selected-to-Active` normal/AO baking and `Sheen = 0` WebP GLB delivery;
- **animates grounded character performances** with Pure-FK relaxed arm pendulums, millimeter bone-parented hand-to-prop sockets, full-episode kinematics checks and animator-authored showcase walk/idle/action GLB clips;
- **locks character consistency across 2D, voice and video:** master-face-locked studio pose sheets, 20-card LoRA datasets, local `Qwen3-TTS` voice casting/cloning, and zero-music hybrid `EEVEE Next AgX → Canon Keyframe → LTX-2.5 22B` clips;
- **gates every milestone through a read-only `qa_critic`** who renders `6×–8×` macro defect sheets across 9 zones + hidden trap angles (`35°` turn, `Blink = 1.0`, `OVERHEAD 145°`, `Boot +22°` heel, `Squat 110°` knees) and blocks promotion until every zone passes `>= 8.5/10`.

Since 0.4.0 the same team also runs **Clip Lab**, a fast line for 10-second 3D clips made from fresh dev and maker posts: a beat sheet first (approved by a critic in about two minutes), schematic Blender clay built with the shipped `scene_kit`, ten automatic pre-gate lint checks, styled keyframes from two parallel art directors, MiniMax H3 for fast action and an LTX "rigid" recipe for slow rigid scenes, one locked music track per clip, and owner Yes/No gates before anything is posted.

For **scene films**, start with an editable blockout in the working engine. The Producer compares the same key views and watches the camera move before ordering finished assets. Build and verify each approved replacement in isolation, then put it back at its recorded contacts. Show work in progress early. Save the full quality sweep for delivery. See [Blockout before detail](3d-animation-studio/docs/blockout-first.md).

New in 0.6.0: **narrated films**, for explainers, breakdowns and making-ofs. The team finds the argument, checks the script for contradictions and invented facts, records the voice first and gives every sentence its own picture. A small kit puts the lines on a beat grid, assembles the film from the newest clips and stills, and checks every clip. The Producer also gets a [playbook](3d-animation-studio/docs/producer-playbook.md): stills before motion, feedback a maker can act on, critics with one question each, and short picture-first updates for you.

### Who is on the team

| Role | Kind | What it does |
|---|---|---|
| Orchestrator (Producer) | manager | Owns the plan, canon, integration, owner gates and all four lines (scene films, narrated films, episodes, Clip Lab); asks the render-branch question at kickoff |
| Planner | manager | Episode script, shot breakdown, look-dev milestones and the scene-film evidence ladder |
| `scout_producer`, `render_ops` | managers, on demand | Clip Lab: fresh-post scouting by likes per hour; render queues by post expiry, finishing and audio-verified delivery. Scene films: `render_ops` is the render TD (branch settings, noise and time budget, determinism, render lock) |
| `fx_artist` | worker | Scene films: volumes, particles, sims and their bakes |
| `scene_builder`, `art_director`, `art_director_2`, `prompt_build_engineer`, `render_node_ltx` | workers | Clip Lab: clay builds on `scene_kit`, keyframes split by scene, prompts, a secondary LTX node |
| `critic` | worker | Clip Lab: beat sheet, clay gate (physics first), key glance and final gate with LTX A/B |
| `modeler_3d`, `rigger_3d`, `animator`, `env_artist`, `videographer`, `sound_director` | workers | Episodes: started on demand in isolated sandboxes (`work/<role>/`) for bounded deliverables |
| `qa_critic` | worker | Episodes: read-only independent `6×–8×` macro visual and physics critic |

The studio docs live in [`3d-animation-studio/docs/`](3d-animation-studio/docs) (plus 14 reusable skills in [`3d-animation-studio/skills/`](3d-animation-studio/skills), including `narrated-film-kit`, `render-realtime-eevee`, `render-offline-cycles`, `clip-lab`, `clip-lab-prompting`, `clip-lab-scene-kit`, `blender-clay-checklist` and `h3-clay-pipeline`):

- `producer-playbook.md`: how the Producer staffs, reviews, gives feedback and talks to the owner;
- `narrated-film-pipeline.md`: voice-led films from argument to publishing;
- `scene-film-pipeline.md`: the scene film line, stage by stage with owner gates, from brief to archive;
- `studio-standards.md`: single-integrator sandbox isolation, EU-legal MIT license rules and visual inspection gates;
- `character-3d-pipeline.md`: pure Blender CAD for robots/props and the Blueprint-Locked Likeness pipeline for organic humanoids;
- `animation-world-pipeline.md`: Pure-FK locomotion, millimeter prop sockets, clone-instancing decoupling and EEVEE Next AgX NaN-safe lighting;
- `video-lora-voice-pipeline.md`: master-face canon locking, LoRA/pose datasets, local `Qwen3-TTS` voice canons and zero-music LTX-2.5 video;
- `qa-critic-rubric.md`: 9-zone `8×` macro audit rubric, trap angles and kinematics/video gates.

## Install

1. Install [Domios](https://domios.dev).
2. Download `media-team.team` or `3d-animation-studio.team` from the [latest release](../../releases/latest).
3. Double-click it, or import it in Domios. Then start the team in your project's folder and say "start".

No setup fields are required. Leave them empty and the producer figures out the product, your language, your timezone and your channels.

You can also add this repository as a team channel in Domios: its root `channel.json` follows the same format as the official channel.

## Safety

The teams are plain text: YAML plus Markdown instructions. There are no binaries, no credentials and no tokens. Read them, or point an agent at this repo and ask it to check. Collectors are read-only and never post, like or follow anything on your behalf.

## License

Apache-2.0. See [LICENSE](LICENSE).
