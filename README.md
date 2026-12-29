# Pudding Guy 1999 — vertical short (1080x1920, 30 fps, 54.29 s)

Rebuilt from scratch in the ricksclips-style-shorts studio route: Blender 5.2.6 (Cycles, painted sets),
2D pose cards inside the 3D sets, narration + word timings kept (`assets/voice.wav`, `assets/words.json`),
Arabic word-timed captions (`captions.ass`), rendered in parallel chunks on GitHub Actions
(`.github/workflows/render.yml`).

- `pudding/pghelp.py` — shared helpers (materials, primitives, text, camera, cards, pile of cups)
- `pudding/sets.py` — builds the 5 painted sets into `work/sets/*.blend`
- `pudding/shots.py` — 13 shot definitions (camera, actors, props, 3D text)
- `pudding/render_chunk.py` — renders global frames of a range
- `pudding/captions.py` — writes the word-karaoke ASS captions
- `studio/puppets/pudding_cards.ts` — pose-card sheet (162 cards in `work/cards/`)
- `docs/`, `NOTES.md`, `ONE_SHEET.md`, `DIRECTION.md`, `docs/OPENING_GRADE.md` — the planning docs
- `checks/` — the skill's checker scripts
