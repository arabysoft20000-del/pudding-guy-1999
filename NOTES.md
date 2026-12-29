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
