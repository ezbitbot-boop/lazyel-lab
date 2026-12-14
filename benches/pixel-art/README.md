# Pixel-art benchmark — rounds 1–3 (2026-11-29 → 12-01)

Three rounds on synthetic pixel-art tasks. Round 1 checks pass/fail on 24 tasks;
rounds 2–3 score quality on 6 large cases with blind pairwise judging.

## Corpus

- Synthetic inputs generated with Pillow/numpy; no real photos or people.
- 24 round-1 tasks: 6 icons, 5 photos, 8 characters, 5 tiles.
- 6 round-2/3 cases: harbour conversion, seamless forest background, item set,
  portrait, walk animation, long game kit.
- Generators: `gen_cases.py` (round 1), `README-round2.md` + round-2 generator.
- Case manifests: `cases-round2.json`, `cases-round3.json`.

## Graders

- `scorer.py` — hard gates (size, palette, transparency, tile seams, sprite
  frames) plus automatic quality.
- Case score in rounds 2–3 = 0.5 × blind win rate + 0.5 × automatic quality.
- Blind judges: Claude Opus 5.5 and GPT-6.2 Astra, both A/B orders. Judges are
  also entrants; agreement κ = 0.35.

## Round 1 — 24 tasks, pass/fail

| Model | Pass | Icons /6 | Photos /5 | Characters /8 | Tiles /5 | Failure |
|---|---:|---:|---:|---:|---:|---|
| Sol (GPT 6.2) | 24 | 6 | 5 | 8 | 5 | — |
| Hydrogen | 24 | 6 | 5 | 8 | 5 | — |
| Sol+super | 24 | 6 | 5 | 8 | 5 | — (SSIM 0.995 vs 0.917, 32 vs 13 min) |
| Neon | 23 | 6 | 5 | 8 | 4 | brick tile seam x/y |
| Astra | 23 | 6 | 4 | 8 | 5 | colour reproduction |
| Carbon | 22 | 6 | 4 | 8 | 4 | brick seam y, fruit-bowl colour |
| Fable | 22 | 6 | 5 | 7 | 4 | seams, transparent background |
| Opus | 21 | 6 | 4 | 7 | 4 | seams, transparency, colour |

Common weakness: seamless tiles and photo colour reproduction.

Text-model runner comparison (same 24 tasks, Oct/Nov): Sol 24, Astra 23,
Fable 22, Opus 21. Wall time 13.2 / 8.5 / 66.8 / 44.3 min.

## Round 2 — 6 quality cases

Overall (5 participants): Neon 81.5, Carbon 76.9, Sol+super 73.9, Sol 73.0,
Hydrogen 56.9. Per case: Neon wins items and portrait; Carbon wins the long game
kit (99.5) and forest background; Sol+super wins the walk animation.

## Round 3 — 10 participants

Round 2 Neon drafts fed to Carbon (route A: Carbon fixes and saves) versus Carbon
critique only (route B: Neon applies the notes).

| Rank | Participant | Overall | Blind mean | Time |
|---:|---|---:|---:|---:|
| 1 | Fable | 86.9 | 77.5 | 109 min, $45.71 |
| 2 | A: Neon→Carbon fix | 82.5 | 68.5 | ~150 min |
| 3 | Opus | 76.0 | 57.6 | — |
| 4 | Neon | 74.0 | 52.8 | 36 min |
| 5 | Carbon | 73.9 | 52.3 | 95 min |
| 6 | Astra | 71.7 | 49.1 | 7 min, $1.58 |
| 7 | B: critique→Neon | 71.0 | 47.7 | — |
| 8 | Sol+super | 68.2 | 41.7 | — |
| 9 | Sol | 66.4 | 38.9 | — |
| 10 | Hydrogen | 54.4 | 13.9 | — |

- A vs Neon blind head-to-head: 19–5; A vs Carbon 15–9. Carbon recorded `redrawn`
  on all 6 cases — it redrew rather than patched.
- A gains: animation +21.5, background +15.3, photo conversion +12.7, game kit
  +5.7; items −1.2, portrait −2.7.
- B is worse than Neon alone (−3.0); it only wins the portrait (+13.9).
- Carbon alone wins the game kit (88.4 vs 79.0 two-stage, 73.3 Neon).

## Decision

`decisions/pixel-art-two-stage.md`. Routing: single drawings on Neon high;
animation/background/conversion/two-stage on Neon high → Carbon medium fix; game
kit on Carbon medium; Fable/Astra paid and opt-in only.

## Files

`pixelart-7models-1130.md` (round 1), `ranking-round2.md|json`,
`ranking-round3.md|json`, `summary-round3-ko.md`, `README-round2.md`,
`pixelart-text-models-1129.md`, `scorer.py`, `gen_cases.py`, case manifests.

## Limits

n=6 large cases, one run each, 10-entry pool, judges are entrants (Opus judge
rated Opus 64.4 vs Astra 50.9), κ=0.35. Two-stage times are serial sums.