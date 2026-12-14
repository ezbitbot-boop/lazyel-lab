# Verdict 120 — generalization and rule v2/v3 (2026-11-27)

The round that decided the flag/fail rule now used by LazyNeon's sensitive and
security roles.

## Purpose

B60 showed the models could find the defects but over-escalated `flag` to `fail`.
This round tested (a) a general rule sentence on unseen cases, (b) a stricter
"disproved means fail" sentence, and (c) v2 vs v3.

## Corpus

- 120 cases from the 600-case synthetic core, disjoint from the B60 sample.
- 40 `pass`, 40 `fail`, 40 `flag`, code-generated labels, exact-match grading.
- Invented citations checked automatically; remaining hits by hand.
- Not bundled (fixture set lives outside the sandbox); case ID lists in
  `set2-*.json`, `set1-inject-pii.json`, `set3-overflag.json`.

## Rounds

| Round | Arm | Cases | Result |
|---|---|---|---|
| R1 | baseline, no rule | 60 (B60) | 50–52/60 |
| R2 | general rule, no trap names | 120 | Neon 81 → 102; Astra 79 → 103 |
| R3 | + "disproved means fail" | 120 | Astra 100 (worse) |
| R3 | + "requirement violation = fail" | 120 | Astra 108 |
| R4 | v2 vs v3 | 120 | Neon 101 → 107; Astra 99 → 107 |

R4 detail:

| Model | bench prompt | v2 | v3 | fail→flag | flag→fail | flag→pass | missed fails | invented citations |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Neon (app) | 81 | 101 | 107 | 5→0 | 13→11 | 0→1 | 0 | 0 |
| Astra | 79 | 99 | 107 | 10→0 | 8→11 | 1→1 | 0 | 0 |

## v3 rule

v2 text plus four decision lines: `fail` also covers requirement violations with
no wrong value (baseless absolute guarantees, `verified` without method or
result, records outside the schema, completion/test claims with no run record)
and anything disproved by the files or a recomputed value; `flag` is for
anomalies neither disproved nor a violation; overlapping findings take the
highest verdict.

## What it changed

- `decisions/sensitive-check-v3.md`
- LazyNeon `50ac9ca` (2026-11-27): `skills/ulw/references/sensitive-check-v3.md`,
  classifier `prompt: "v3"`.
- v2 kept in the repository as the measured baseline.

## Files

- `astra-s120-results.jsonl` — Astra, general-rule run.
- `astra-s120v3-results.jsonl` — Astra, v3-rule run (120 verdicts; distribution
  40 pass / 51 fail / 29 flag, 87 findings).
- `TASK-s120.md`, `TASK-s120v3.md` — exact prompts (v3 includes the four-line rule).
- `set*.json` — case ID lists by family.
- `prompt-v2.txt` — earlier prompt text.

## Limits

- n=120, synthetic, one run per case, app default thinking level.
- Remaining weakness: over-severity. `flag → fail` is 11/120 for both models.
- One `flag` case with decomposed Hangul (NFD) went to `pass` under v3.
- The s120v3 Astra file is a run record; its correctness is 108/120 only when
  scored against the 120 labels with the R3 rule, not by its verdict distribution.

## Rerun

Use the same 120 case IDs, the prompt in `TASK-s120v3.md`, and exact-match
grading. Report fail→flag, flag→fail, flag→pass, missed fails and invented
citations separately.