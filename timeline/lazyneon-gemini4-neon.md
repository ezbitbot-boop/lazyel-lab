# LazyNeon — Gemini 4 Neon / Hydrogen / Carbon (2026-11-19 → 2026-12-02)

Repository: LazyNeon core HEAD `5c0514e` (2026-12-02), workspace `ea46927`,
pixel fork `f3e7475`.

This is the era with the most measured routing data: verdict rules, app rounds,
OCR/STT, pixel art, and harness overhead. The rule was "measure on synthetic
corpora, then change one routing field".

## Chronology

| Date | Event | Result | Where |
|---|---|---|---|
| 2026-11-19 | fork from LazyArgon `41eb133`; 0.1.0 | Neon routing proposed, all Neon numbers `[미측정]` | `CHANGELOG` |
| 2026-11-20 | 0.2.0 | Neon owns gates; Hydrogen executes; Argon removed from routing; historical numbers kept | `decisions/neon-gate-routing.md` |
| 2026-11-20 | 0.3.0 | independent core state, gate enforcement, long-context routing | `CHANGELOG` |
| 2026-11-20 | 0.4.0 | Hydrogen excluded from PII/security/forensic/evidence work; injection pre-filter | `CHANGELOG` |
| 2026-11-26 | model-doc reconciliation | 512K in-Antigravity Neon; 1,048,576 only via API; Carbon medium fallback; Flash-Lite removed | `decisions/carbon-long-context.md` |
| 2026-11-26 | subagent tier audit | `pro` observed running as Hydrogen XHigh 33/33; no subagent reaches Neon | `decisions/subagent-pro-hydrogen.md` |
| 2026-11-27 | B60 dummy verdict baseline | Carbon 52/60, Astra 51, Neon 50, Hydrogen 50; 9/10 misses ambiguous | `benches/verdict-b60/` |
| 2026-11-27 | 120 unseen cases R1–R4 | v3 rule: Neon 101→107, Astra 99→107; 0 missed fails, 0 invented citations | `benches/verdict-120/`, `decisions/sensitive-check-v3.md` |
| 2026-11-27 | omo/ulw harness bench | all 5/5; ulw 44k tokens vs plain 57k; omo/dori 1.5–1.9× tokens, 3.4× RSS | `benches/omo-ulw/` |
| 2026-11-27..29 | Gemini app rounds R6–R9 | plan→execute 13/13; OCR 0.0/0.0/1.1%; review 4/4 vs 3/4; F12 no signal | `benches/app-r7-r9/` |
| 2026-11-30 | pixel-art round 1 | Hydrogen 24/24, Sol 24/24, Neon 23, Carbon 22, Opus 21 | `benches/pixel-art/` |
| 2026-11-30 | pixel-art round 2 | quality ranking over 6 cases; Neon best on items, Carbon on backgrounds | `benches/pixel-art/` |
| 2026-12-01 | pixel-art round 3 | Neon→Carbon fix 82.5 vs Neon 74.0; critique-only 71.0 rejected | `decisions/pixel-art-two-stage.md` |
| 2026-12-01 | task-type recipes | PDF translation, shorts, textbook solutions; measured parts cite R7–R9 | `CHANGELOG` |
| 2026-12-02 | token-saving rule 17 | secondary-source rules adopted with work behaviour only, no numbers | `decisions/token-saving-rule-17.md` |

## Routing shape at the end of the era

| Task kind | Role | Model |
|---|---|---|
| final review, security, forensic, plan, judgment, sensitive | Neon high | `gemini-4-neon-high` |
| implementation | Neon high → medium fallback | `gemini-4-neon-high` |
| count/extract, media transcribe, mechanical | Neon medium | `gemini-4-neon-medium` |
| long execution / parallel workers | Hydrogen high (never a gate) | `gemini-4-hydrogen-high` |
| long context | Neon high → Carbon medium | `gemini-4-carbon-medium` |
| pixel art kit | Carbon medium alone | `gemini-4-carbon-medium` |
| pixel art two-stage / conversion | Neon high draft → Carbon medium fix (separate session) | session pair |

Evidence for each row is in `benches/app-r7-r9/model-routing.md` and the decision
pages. The classifier and routing table are code (`classify-task.mjs`,
`model-routing.json`), not prose.

## What the tests fixed

- **Verdict rule v3** replaced v2 for every role whose prompt requires a
  flag/fail rule. It adds four decision lines: requirement violations and
  disproved claims are `fail`; unproven anomalies stay `flag`; overlap takes the
  highest verdict.
- **Batch-size limits**: Carbon 2–4 tasks or 10 OCR images per batch; Neon
  adversarial review ≤2 cases; large batches fail silently.
- **Hydrogen never gates**: it had the most clean false alarms (10/33 on 100
  cases, 36% on the v2 retest).
- **Carbon medium as long-context fallback**, because Carbon high hallucinated at
  11.4% vs 4.2% medium (secondary source) and was latency-bound.
- **No subagent reaches Neon**, so Neon-only gates refuse to delegate in a
  non-Neon session instead of silently running on Hydrogen.
- **Pixel-art two-stage routing**, from round 3: Carbon redrew all six drafts;
  the critique-only route made Neon worse.

## Limits

- Neon host tiers are still `[미측정]`; all app numbers are app-only.
- Most cells are n=1 per case; the pixel-art judges agree only at κ=0.35.
- The token-saving rules are secondary-source behaviour, not measurements.

## Sources

- `benches/verdict-b60/`, `benches/verdict-120/`, `benches/ocr-stt/`,
  `benches/app-r7-r9/`, `benches/pixel-art/`, `benches/omo-ulw/`
- `benches/app-r7-r9/model-routing.md` (verbatim, 2026-12-02 state)