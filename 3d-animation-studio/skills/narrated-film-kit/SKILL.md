---
name: narrated-film-kit
description: Three small scripts for voice-led films (explainers, breakdowns, making-ofs). Puts recorded lines on a beat grid, assembles the film from the newest clips, stills or placeholder cards with balanced subtitles, and checks clips for wrong size, missing frames, frozen frames and jumps.
---

# Narrated film kit

Python 3.10+ and ffmpeg/ffprobe on PATH. No other packages. The scripts only write the files you name and a `_tmp` folder. The film is never overwritten.

## Project folder

```
lines.json      [["1","A01","First sentence."], ["1","A02","Second."]]   chapter, line id, text
vo/A01.wav      one recording per line (wav, mp3 or m4a); optional vo/A01.json with character times
gaps.json       optional: {"A02": 1.5}   silent picture time after a line, in seconds
SHOTLIST.md     table rows: | 1a | 0-8 | A01 | what the picture shows |
shots/**/1a.mp4   final clips, with 6 extra frames at each end
stills/**/1a.png  stills used until the clip exists
```

`vo/A01.json` holds `characters`, `character_start_times_seconds` and `character_end_times_seconds`. Without it subtitles are timed by text length.

## Use

```
python timeline.py PROJECT [--bpm 120] [--start 0.5]       writes timeline.csv
python assemble.py PROJECT out.mp4 [--height 540] [--audio mix.wav] [--end 495.75]
python check_clips.py clip1.mp4 clip2.mp4 [--strip strip.jpg]
```

- Run `timeline.py` first and copy its times into the shot list. The voice is the clock.
- The first shot starts at 0. A shot lasts until the next one starts, so there are no holes. Shots in the list must be in the film's order of time.
- Without `--audio` the film carries the voice only. Pass the finished mix for reviews.
- `assemble.py` prints every shot that is still a card or a still, has the wrong size or is too short.
- `check_clips.py` reports repeated frames and the largest jump. A jump can be a wanted cut; look at the frame. A strip shows eight frames per row, evenly spread.
- These checks measure. Somebody still has to watch the film at normal speed with sound.
