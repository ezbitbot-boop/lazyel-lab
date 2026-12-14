# LazyNeon Workspace archives — R7/R10/R11 test evidence

Four private repositories were cloned read-only to `/tmp/lazyel-harvest/repos`:

| Repository | Head | Commits | Size | Note |
|---|---|---:|---:|---|
| `lazyneon-workspace-archive-2` | `4b31431` | 1 | 29 MB | canonical copy used here |
| `lazyneon-workspace-trash-1120` | `a947c59` | 1 | 29 MB | differs from archive-2 only by `.mailmap` |
| `lazyneon-workspace-private-archive` | `ee9a095` | 1 | 29 MB | differs by `.mailmap` + one r7 log (path sanitization) |
| `lazyneon-history-private` | `b945b44` | 20 | 46 MB | core repo, separate page |

All three workspace archives carry the same commit subject ("LazyNeon Workspace
0.1 — curated forensic/legal domain skills"), but different trees. `archive-2` is
used because its r7 logs are sanitized to `<SANDBOX>`; the private copy differs in
`r7-test-results/high-1-before.txt` (26,867 vs 26,645 bytes, real paths).

## R7 — mutation testing of the workspace guards

`r7/summary.json`: five findings, each mutated and restored.

| Finding | Mutation | Mutant exit | Restored exit | Files restored byte-for-byte |
|---|---|---:|---:|---|
| high-1 | always unavailable, exit 0 | 1 | 0 | yes |
| high-2 | detected text + star | 1 | 0 | yes |
| medium-5 | pip execution under `if False` | 1 | 0 | yes |
| medium-6 | constant MD5 and SHA1 | 1 | 0 | yes |
| medium-7 | silent early exit for report | 1 | 0 | yes |

Raw logs: `r7/*-mutation.txt` (the failing mutant run) and `r7/*-restored.txt`
(the passing restoration). `r7/final.txt` = 156 passed in 35.44 s; `r7/after.txt`
= 66 passed in 7.93 s; restored subsets: 18 passed + 2 deselected, 13, 2, 13, 1.
`r7/reproduce_mutations.py` is the mutation driver.

The 24,034,225-byte `medium-6-mutation.txt` is excluded (>2 MB); its one-line
result is in `summary.json`.

## R10 — workspace balancing

`r10/baseline-summary.txt` records the failures before the balancing fixes;
`r10/regressions-tail.txt` shows the regression suite after. The final run:

```
1227 passed, 5 skipped, 17 deselected, 1114 subtests passed in 119.70s
```

Node after: 6 tests, 6 pass, 0 fail. `r10-workspace-balancing.md` maps 30 review
items to implementation and regression tests. `r10/offline-before-summary.txt`
shows 2 failures before (YouTube consent, HWP olefile), kept as the baseline.

## R11 — validation

`r11-workspace-fixes.md` lists the fixes; `r11-validation-tail.txt` records
608 passed in 84.80 s against baseline `a28c647` of 117 failed / 9 passed.

## RESULTS.md and the 0.1.0 review

`RESULTS.md` is the 0.1.0 review: 31 skills classified KEEP / KEEP-AFTER-FIX /
DROP, with two failures explained (legal draft 60→65%, HWP `olefile` missing).
Test evidence recorded there:

- main pytest run: **1 failed, 747 passed, 8 skipped, 1114 subtests passed in
  44.51 s** — the only failure is HWP5 without `olefile`.
- safe mixed-file run: **25 passed, 2 deselected**.
- node: **5 tests, 5 pass, 0 fail**.

`node-final.txt`, `python-final.txt`, `python-safe-mixed.txt` are the raw tails.
`deleted-test-cases.json` and `skill-status.json` record what was removed and each
skill's classification.

## EVAL corpus

`eval/` is the 47-file synthetic app-test corpus (`ANSWER_KEY.md`, `EVAL.md`,
`chats/`, `docs/`, `logs/`, `media/`). Fake names and fake PII only; no real case
data. It defines absence, presence and pipeline questions for an Antigravity
session. **No run results are included** — C4 needs a real audio file and a
separately held transcript. The corpus is evidence of the test design, not of a
score.

`LIVE-CHECKS.md` is a historical case-mode live check (agy 1.5.8, Argon high,
2026-11-14) against a synthetic evidence folder; it is explicitly not evidence of
0.1.0 host compatibility.

## What this establishes

The workspace tests are guard/correctness tests, not model-quality tests. They
show that the hooks and guards fail closed under mutation and that the archived
workspace's test suite is green except for the documented HWP dependency.

## Excluded

- `r7/medium-6-mutation.txt` (24 MB).
- `deleted-files.json` / `deletion-reference-audit.json` (removal inventory, not
  test evidence).
- `.git` directories, `node_modules`, caches.
- The private core repo's `docs/argon-field-notes.md` (real-case sessions).

## Provenance

Clones on 2026-12-06. Full SHAs: archive-2
`4b3143132de20abc28390d32826b1a3d9b05274e`; trash
`a947c594a98b180df9ccb1a0f219c7f921b19efe`; private archive
`ee9a095a5bf041703bd0b718f28c300240b62376`.