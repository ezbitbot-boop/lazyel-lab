# Pixel-art two-stage routing

**Changed:** routing split by task kind after round 3 (2026-12-01):

| Task | Route |
|---|---|
| items, icons, portraits, single drawings | Neon high alone |
| animation/sprite sheets, backgrounds/tiles, explicit best-quality | Neon high draft → Carbon medium fixes or redraws |
| photo/illustration → pixel art | Neon high draft → Carbon medium fixes or redraws |
| long game kit | Carbon medium alone, Neon high fallback |

Carbon critique applied by Neon is not used. Hydrogen is excluded. Fable/Astra are
paid opt-in only. `pixel_art_fix` is a separate Carbon session because no subagent
tier reaches Carbon.

**Date:** 2026-11-30 (round 2 split, `7686808` / `c9aa98e`) → 2026-12-01 (round 3,
`96e32bd`).

**Repo:** LazyNeon `7686808`, `c9aa98e`, `96e32bd`.

**Test that justified it:** round 3, 6 quality cases, 10 participants, blind
pairwise judging.

| Route | Overall | vs Neon | vs Carbon |
|---|---:|---:|---:|
| A: Neon→Carbon fix | 82.5 | 19–5 | 15–9 |
| B: Carbon critique → Neon fix | 71.0 | 11–13 | 7–17 |
| Neon alone | 74.0 | — | — |
| Carbon alone | 73.9 | — | — |

A gains animation +21.5, background +15.3, photo +12.7, kit +5.7; loses items
−1.2 and portrait −2.7. Carbon redrew all 6 drafts. B only won the portrait
(+13.9) and made animation (−14.1) and items (−9.8) worse.

**Evidence:** `benches/pixel-art/README.md`, `ranking-round3.md`.

**Limit:** n=6, one run per case, κ=0.35, judges are entrants, two-stage times are
serial sums (~19 min extra per case).