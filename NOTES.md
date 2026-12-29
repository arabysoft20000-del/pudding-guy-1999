# Notes (every note the user gives, numbered, never deleted)

Check every frame against the WHOLE list before the user sees anything. Add each new note the moment it is given,
with the user's own words. If a note can be measured, it also becomes a check.

| # | Date | Note (user's words) | Rule it becomes | Check that enforces it |
|---|---|---|---|---|
| 1 | 2026-12-29 | «احذف كل هذا العمل وابدا من جديد اترك الصوت والتوقيت ورندر علي github وتبع تعليمات الاداه /ricksclips-style-shorts» | Rebuild from scratch in the studio route; only `voice.wav` + `words.json` are kept; render on GitHub Actions; follow the skill's 7 prompts, checks and gate | clean project tree; `words.json` unchanged; workflow file + successful Actions run |
| 2 | 2026-12-29 | "the hook is too still" (skill rule) | motion comes from acting (pose swaps, flying props, reactions), never from camera shakes | still_frame.py + smooth_camera.py |
| 3 | 2026-12-29 | "hands never change colour" (skill rule) | pose cards keep the same hand/face palette in every pose | contact sheet of all poses per character |
| 4 | 2026-12-29 | "nothing goes through anything" (skill rule) | cards stay behind counters/tables; props animated along free arcs | pass_through.py + collision strips |
| 5 | 2026-12-29 | "the room came out purple" (skill rule) | warm key + cyan-cool fill, no orange+blue mix | ground_colour.py |
| 6 | 2026-12-29 | Opening must beat the wall before animating | cashier doubts him in frame 0–3 s; face + pile in frame 0 | docs/OPENING_GRADE.md + first 3 s of still_frame.py >= median |
| 7 | 2026-12-29 | Captions band stays clear of faces | captions sit in the lower band (74–84 % height), feet <= 64 % of frame | frame strips + ASS layout |
| 8 | 2026-12-29 | "signs came out as boxes on the runner" (found in preview) | fonts are packed into every set .blend and the repo ships assets/fonts (DejaVu); shot-time text uses the same repo font | `pack_fonts.py` + renders on GitHub Actions show words, not boxes |
| 9 | 2026-12-29 | "reference-style captions are bigger and always on" (skill rule) | Cairo 86 px (auto-fit 74-86 px), heavy outline, gold karaoke; lower band clear of faces | captions.ass + stills at 1.2 s / 25.5 s |
| 10 | 2026-12-29 | "sound: SFX pinned to frames ~3/s, one music bed ~20 LU under the voice" (skill rule) | `pudding/audio_mix.py` synthesizes 205 cues (3.8/s) from the shot/pose data and a music bed at -35 LUFS vs stereo voice -15 LUFS | audio_mix.log in the artifact (20.0 LU gap) |
| 11 | 2026-12-29 | "the hook was too still: first 3 s below median" (still_frame FAILS) | S1 split into tight two-shot S1a (0-1.3 s, big figures, interleaved pose flips) + wide cup-rain S1b (1.3-4.9 s, push-in); every shot's camera is one bell per move with <= 8 f rest | still_frame.py on local 270x480 S1 render + final video; smooth_camera.py |

