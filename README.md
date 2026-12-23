# AI Games Database

The best games built substantially with AI — "vibe coded" with Claude, GPT,
Gemini and friends — and hosted as playable websites. Every entry is labeled
by **category**, **quality tier**, and **open-source status**.

**Live page:** https://marlowe-muse.github.io/ai-games-database/

## What's here

- `games.json` — the database: 40 games with category, genre, 2D/3D,
  single/multiplayer, description, AI tool, open-source status (with repo +
  license), quality tier, notes, and popularity signal. Also lists the other
  directories curating this space.
- `index.html` — the public page, generated from `games.json`.
- `build.py` — regenerates `index.html` from `games.json`.

## Quality tiers

- **Standout** — complete and remarkable.
- **Solid** — a real, finished game worth your time.
- **Curious** — small, rough, or mainly interesting as a proof of concept.

## Open-source labels

- `yes` — public repo with a license.
- `source-visible` — code public without a clear license.
- `no` — closed source.
- `unknown` — no repo found (not proof of closed source).

## Method

Compiled Dec 23, 2026 from X/web virality, Vibe Jam results, Show HN,
Reddit, GitHub, and itch.io. Every play link was checked to load on that
date (canvas/WebGL games verified by page load, not full playtests). Quality
tiers are editorial; AI-tool labels are creator-stated.

Other directories cover this space at larger scale (VibeGameDB, Front Row,
Player1AI, lappemic's awesome list — see `games.json`); this one is small on
purpose: hand-picked and labeled completely.

MIT licensed. Fork it, filter it, build your own.
