# Narrated film pipeline

The fourth production line: explainers, breakdowns and making-of films in which a voice carries the story and every picture explains the sentence being said. Usually 16:9 and several minutes long, or a short vertical version of the same idea.

`idea -> argument -> script -> voice -> timeline -> bible and shot list -> shared set -> stills -> motion -> assembly -> one-question critics -> polish -> owner -> publish`

The voice comes first on this line, by design. It overrides the silent picture lock of scene films, because the words set the timing of every shot. Music stays a sketch until the picture is cut.

## 1. Find the argument

- Write the idea as one sentence that somebody could disagree with. "How my tool works" is a topic. "Writing a tool for one job is no longer crazy" is an argument.
- Order the chapters so each one answers the question the previous one raised: claim, why people doubt it, why I needed it, what changed, proof, the catch, who should not do it, conclusion.
- Include the real mistake. The rejected version is often the best chapter. Show it at its real quality and never make it look worse than it was.
- Test the draft for contradictions, repeated points, detours away from the promise, and claims nobody checked. Read chapter 1 and the catch side by side: they contradict each other most often.
- Cut before you stretch. A dense eight minutes beats a slow ten.

## 2. Write for the ear

Short spoken sentences, one thought each. A concrete comparison before the technical name. Real numbers. No trailer language, no sales pitch, no lesson at the end. Read it aloud once.

## 3. Record and lock the timeline

- One file per sentence group, one take first. Regenerate single lines, never the whole set. Synthetic voices need the consent of the person whose voice it is. Keep every take and log the settings.
- Dense explanations need a slower delivery than a short clip.
- Transcribe the takes and compare them with the script. That proves the words. It does not prove the performance, and only a person can judge that.
- Place the lines on a beat grid with `skills/narrated-film-kit/timeline.py`. Reserve silent stretches on purpose: after a big idea, and wherever the picture deserves to be alone.

## 4. Shot list

- One row per sentence group: ID, start-end, voice line, picture. Shots usually last 3-8 seconds. A longer shot must keep developing.
- Read the picture column alone. If it does not tell the story without the voice, fix the picture.
- Give every returning set a new camera and a new state.
- Decide the joins in the list: which shape, colour or movement hands over to the next shot. Continuous joins share one camera calculation.

## 5. Real change beats edited change

When the voice says something disappears, remove it in the scene: switch the geometry, the light or the shader layer. Re-render old versions from their own sources at the new frame shape. Do not crop, stretch or pad old footage to fit.

## 6. Assembly

- Assemble from the first hour with placeholders: `skills/narrated-film-kit/assemble.py` uses the newest clip, otherwise the still, otherwise a dark card. The gaps are visible at once.
- Clips carry six extra frames at each end. Continuous joins are cut hard, without a dissolve.
- Subtitles are split evenly, at commas where possible, with no single word left alone.
- Constant music level under speech. No jump up in pauses, except the openings chosen in the cue sheet.

## 7. Checks before the owner

- `check_clips.py` on every clip: size, frame count, repeated frames, jumps.
- Whole film: every join, subtitles against the picture, loudness and true peak, the first three seconds without sound.
- Then the critics, one question each. See `producer-playbook.md`.
- Tell the owner which parts were watched at real speed and which were only measured.

## 8. First seconds

The first frame is the thumbnail of the scroll. Start with the film's strongest image and a clear subject. Large text if there is text. A grey, dark or empty opening loses viewers before the first sentence ends. For a short version, consider a different opening from the long one.

## 9. Publishing

- One text and one cover per platform. Check how the cover is cropped in the profile grid.
- Fill the form, compare it word for word with the approved text, look at the screen, then publish. Only with the owner's clear order for that post.
- Never accept new data-sharing, contact or voice-reuse permissions for the owner. Choose the protective option and report it.
- Answer platform questions about synthetic content the way the owner decides, after telling them what the rule says.
- Open the published page and confirm title, cover and playback before reporting it as done.
