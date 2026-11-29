# Independent QA-Critic Audit Rubric (Read-Only Gate)

The **QA Critic** exists to eliminate creator bias. Never edit production files; render tight macro inspection sheets strictly inside `work/qa-critic/` and issue a hard **`PASS`** or **`HARD REJECT — FIX LIST`**.

## A. 9-Zone 8× Macro 3D Character & Rig Audit
Render `1024×1024` `6×–8×` macro close-ups + wireframe overlays under clinical studio lighting AND run quantitative mesh/bone/weight checks:

| # | Zone | Pass Standard (`>= 8.5 / 10` Required on EVERY Zone) | Automatic Showstoppers (`HARD REJECT`) |
|---|---|---|---|
| 1 | **Forehead, Crest & Eyes** | Crisp satin headgear bevels, clean skin albedo matching `#01` canon, recessed glossy eyeball spheres with catchlights & blink/expression controls | Forehead bake tears, flat painted clay eyes on voxel grid, missing catchlights, lumpy crest |
| 2 | **Earpods, Jawline & Profile** | Clean concentric CAD earpods, crisp continuous jawline rim, real emissive cyan rings (`Emission >= 3.0`) | Dented clay earpods, dead cyan paint (`Emission = 0`), smeared temple wings |
| 3 | **Neck, Collar & Seam** | Head centered (`|X| <= 0.5 mm`), `0` n-gons, continuous neck seated cleanly inside separate standing collar | Visible throat gap/slit, offset head, chewed collar trim, floating shards |
| 4 | **Coat Skirt & Trousers** | Independent double-sided pure-quad coat skirt (`0` holes) over intact separate trousers underneath | Swiss-cheese bake holes, coat welded onto thighs, jagged black hem streaks |
| 5 | **Hands, Fingers & Bracers** | Complete 5-finger gloved hands with intact rounded thumbs, clean wrist bracers with emissive LEDs | Chopped/amputated thumb stumps, fused mitten fingers, knuckle blobs, dead LEDs |
| 6 | **Boots, Ankles & Foot Rig** | Crisp CAD boots flush at `Z = 0.000`, `foot.L/R` head at true ankle (`Z ~ 75–90 mm`), horizontal `toe.L/R` | Melted/cracked boot textures, floating shin-height ankle bones, upward-sloping toes |
| 7 | **Overhead 145° Pose** | Rigid/damped pauldrons hold solid metallic shape, clean clavicles & armpits, exact L/R bone symmetry (`<= 0.1 mm`) | Pauldrons curling like rubber chips, armpit collapse, `> 1 mm` L/R bone asymmetry |
| 8 | **Deep Squat 110° Pose** | Coat skirt flares cleanly around separate intact thighs with zero tearing or background bleed | Torn stringy ribbons, ballooned diaper crotch, background visible through mesh |
| 9 | **Silhouette & Materials** | Accurate proportions, tailored fabric hue (`Sheen = 0`), true satin metal roughness, live glowing emissives | Washed-out grey dark fabric, greenish/muddy color drift, clay-like metal |

## B. Animation & Physics Audit Gate
- Full-episode automated kinematics check: `fast_runs = []`, `spins = 0`, `leg_over = 0`, `back_knee = 0`, `armR_over = 0`.
- Tight 2-angle close-ups on every hand-to-prop pickup and placement (`<= 1 mm` snap tolerance, zero ghost props outside active windows).

## C. Hybrid Video & Dataset QA Gate
- Inspect `2.5×` zoomed face crops across Start / Mid / End frames side-by-side against `#01/#02` Master Face Canon.
- Inspect the last 5 frames of every clip for double-exposure tail ghosting.
- Inspect full `1024×1024` frames for busy floor micro-circuit clutter, hallucinated wall lamps, extra fingers, or background music leakage.
- On 3D humanoids, ALWAYS render the hidden **trap angles** that full-body front previews conceal: **Direct Side-by-Side vs `#01` Canon & 4-Angle Hero Bust Blueprint** (catches wide-eyed/melted likeness drift, missing 3/4 earpod LEDs, undersized pauldrons, or glossy skin), **`35°` Head Turn + Smile** (catches chin-strap/headgear shear from neck weight bleed), **Back of Head** (catches leftover scan ridges or crown AO seams), **Back of Waist** (catches double belts), **`Blink = 1.0`** (catches half-open eyes), **`Stride 32°` & `Squat 110°` knees** (catches knee-pad clipping or floating shark-fins), **`Boot Flex +22°/-18°` rear heel** (catches trouser heel poke-through or ankle gaps), **`OVERHEAD 145°` front & back** (catches armpit sleeve flaps or curling pauldrons), and **`Hand Curl`** (catches detached finger seams).
