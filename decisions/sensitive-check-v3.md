# Verdict rule v3

**Changed:** `skills/ulw/references/sensitive-check-v3.md` replaces v2 for every
role whose prompt requires a flag/fail rule (`pii_inject_docfmt`,
`security_audit`). v3 = v2 + four decision lines:
`fail` also covers requirement violations with no wrong value and anything
disproved by the files or a recomputed value; `flag` is for anomalies neither
disproved nor a violation; overlaps take the highest verdict. The classifier reads
the rule version from the role's `prompt` and emits `prompt: "v3"`.

**Date:** 2026-11-27.

**Repo:** LazyNeon `50ac9ca`.

**Test that justified it:** 120 unseen synthetic cases (40 pass/fail/flag),
exact-match grading.

| Model | bench prompt | v2 | v3 |
|---|---:|---:|---:|
| Neon | 81 | 101 | 107 |
| Astra | 79 | 99 | 107 |

fail→flag 5→0 (Neon) and 10→0 (Astra); 0 missed fails; 0 invented citations. The
general rule was validated on cases disjoint from the 60-case baseline, so the
gain was not overfitting.

**Evidence:** `benches/verdict-120/README.md`, `benches/verdict-b60/`.

**Limit:** over-severity remains: `flag → fail` 11/120 for both models. One NFD
Hangul `flag` case went to `pass`. App-only measurement, default thinking level.