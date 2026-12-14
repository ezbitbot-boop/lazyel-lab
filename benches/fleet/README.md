# Lazy fleet — test/bench/eval evidence across all 15 repositories

Full clones supplied by the lead at `work/lazyel-plan/ref/`. Read-only: no
`fetch`, no checkout, no write-back. Five repos are already covered in depth
elsewhere (`LAZYANTIGRAVITY`, `lazyneon`, `lazyneon-history-private`, the three
workspace archives); this page records what the other ten hold and what was
copied.

## Inventory

`inventory.tsv` — repo, HEAD, head date, remote branch count, tag count, tags.
`branches-tags.txt` — every remote branch and tag with commit and date (116
refs).

| Repo | HEAD | Date | Branches | Tags | Test files | Evidence available | Copied here |
|---|---|---|---:|---:|---:|---|---|
| `LAZYANTIGRAVITY` | `98e0a25` | 2026-11-08 | 6 + main | 11 | 70 | releases, PRs, branches, bench history | `../lazyantigravity-*` |
| `lazyargon` | `41eb133` | 2026-11-16 | 27 + main | 1 | 13 | **Argon routing doc with measurements** | `lazyargon/model-routing.md`, test list |
| `lazyargon-workspace` | `35039ad` | 2026-11-15 | 5 + main | 1 | 55 | 650+ test suite, eval tooling | test list |
| `lazyneon` | `5c0514e` | 2026-12-02 | 7 + main | 0 | 45 | measurement protocol, routing doc | test list (routing in `../app-r7-r9/`) |
| `lazyneon-workspace` | `ea46927` | 2026-11-30 | 1 + main | 0 | 84 | `docs/review` identical to archive-2 | test list |
| `lazyneon-pixel` | `f3e7475` | 2026-12-02 | main | 0 | 16 | offline synthetic suite, changelog | `lazyneon-pixel/CHANGELOG.md`, test list |
| `lazyneon-history-private` | `b945b44` | 2026-11-23 | main | 0 | 29 | 20-commit history | `../lazyneon-history-private/` |
| `lazyneon-workspace-archive-2` | `4b31431` | 2026-11-20 | main | 0 | 84 | R7/R10/R11 | `../lazyneon-workspace-archives/` |
| `lazyneon-workspace-trash-1120` | `a947c59` | 2026-11-20 | main | 0 | 84 | identical + `.mailmap` | compared |
| `lazyneon-workspace-private-archive` | `ee9a095` | 2026-11-20 | main | 0 | 84 | one r7 log path differs | compared |
| `lazyothers` | `0ffe42a` | 2026-11-08 | 3 + main | 0 | 27 | changelog, eval baseline tool, fixtures | `lazyothers/CHANGELOG.md`, `fixtures.json`, test list |
| `lazydiagram` | `446c22e` | 2026-11-04 | 2 + main | 0 | 1 | one test file, no results | test list |
| `lazyagentic` | `601ef48` | 2026-11-04 | 3 + main | 0 | 4 | **72-case lint-rule eval corpus + runner** | `lazyagentic/corpus.jsonl`, test list |
| `lazyforensic` | `9a85c75` | 2026-11-25 | 7 + main | 12 | 47 | 53 KB review/test changelog, 12 release tags, eval corpus | `lazyforensic/CHANGELOG.md`, test list |
| `lazyradar` | `fea11a8` | 2026-11-30 | main | 0 | 5 | public GitHub-metrics data, tests | test list |

## What each new repo contributes

### lazyargon — the original Argon measurement document
`docs/model-routing.md` (145 lines) is the source of the Argon-era tables reused in
`benches/verdict-120/` and `benches/implementation-arms/`: 100-case verdict
(Argon 72, Carbon 62 in 86 answered, Hydrogen 65), 41 hard cases (Argon medium =
high 22/41, 14.3 vs 42.1 s, 52k vs 207k output tokens), F13 arms, STT/OCR notes.
Copied verbatim. The repo has 27 remote feature branches and one tag
(`apex-v2-snapshot`); branch refs are in `branches-tags.txt`.

### lazyargon-workspace — 650+ test suite, no saved results
`README.md` documents `node scripts/run_tests.mjs` as "650+ tests over `test/` +
`tests/`". No results file is committed. It carries the eval toolchain
(`scripts/eval_baseline.py`, `scripts/eval_compare.py`) and the same 47-file
synthetic eval corpus later reused by LazyNeon Workspace. Only the test inventory
is copied; the corpus is already archived at
`../lazyneon-workspace-archives/eval/`.

### lazyneon — protocol, not results
`docs/measurement.md` is a measurement protocol (paired runs, fixed prompts,
unavailable counters null), not a run. Test inventory only; the actual app/bench
results live in `../app-r7-r9/`, `../verdict-*` and `../pixel-art/`.

### lazyneon-workspace — duplicate review evidence
`docs/review/` is byte-identical to `lazyneon-workspace-archive-2/docs/review`
(`diff -rq` empty). The archive copy is used; nothing duplicated.

### lazyneon-pixel — synthetic pixel toolkit tests
16 Python test files (`test_timing`, `test_validation`, `test_plugin`,
`test_lighting`, `test_font`, `test_iso`, `test_cvd`, `test_image_tools`,
`test_palette_exchange`, …). `CHANGELOG.md` states an "offline synthetic test
suite"; no result log is committed. Changelog + test list copied.

### lazyothers — eval baseline tool and fixtures
`tests/fixtures.json` holds synthetic Korean writing samples (no names or contact
data) used by `scripts/eval_baseline.py` / `eval_compare.py` to snapshot Korean
humanisation quality. `CHANGELOG.md` records the test-runner fix (repo `.venv`
python, `olefile` failure). Fixtures, changelog and test list copied.

### lazydiagram — one test, no results
`test/diagram_templates.test.mjs`; `npm test` runs `node --test test/*.test.mjs`.
No result artifact. Test list only.

### lazyagentic — lint-rule evaluation corpus
`enforced/mcp/lint-rules/eval/corpus.jsonl` is a 72-case synthetic corpus
(violation/clean labels per rule, e.g. `park-da`, `park-compound`) with
`run_eval.mjs`. This is an evaluation set, not a scored result. Corpus copied;
test list copied.

### lazyforensic — adversarial review history and eval corpus
- `CHANGELOG.md` (53 KB) records the D17/D21/D24 GPT adversarial review rounds,
  the coverage-audit guard pack (pytest 6 cases), CI moving from
  `unittest discover` to `pytest`, and the 1.7.2 release fixes. Copied verbatim.
- 12 tags `v1.1.0` … `v1.7.2`; refs in `branches-tags.txt`.
- `test/fixtures/eval/` is the same 47-file synthetic corpus as LazyNeon
  Workspace (`EVAL.md` sha256 identical); already archived, not duplicated.
- 47 test files; no run log committed.
- **Excluded:** `examples/nps-2009-canon2/` and any court-evidence samples. Their
  provenance was not verified as synthetic; not copied.

### lazyradar — public metrics, not a model bench
`data/global_creations.json` is public GitHub repository metrics for the weekly AI
radar; `data/history/` holds weekly snapshots. This is data, not a test result.
Five tests, test list copied; data left in place.

## Synthetic / provenance check

- `lazyothers/tests/fixtures.json`: synthetic Korean prose, no personal data.
- `lazyagentic` corpus: synthetic rule-violation sentences, no personal data.
- `lazyforensic` CHANGELOG: no phone/RRN/email patterns; review prose only.
- `lazyforensic` examples/case samples: **excluded**, provenance unverified.
- `lazyneon-pixel`, `lazydiagram`, `lazyradar`: test source only, no fixtures.

Secret scan over `benches/fleet` found no credentials and no contact data.

## What is missing across the fleet

- No repository except the LazyAntigravity/Neon benches keeps raw model-run
  results; the rest keep test code and CI commands, not output logs.
- `lazyforensic` release notes were not fetched from GitHub; the changelog and
  tags are the local evidence.
- `lazyargon` and `lazyneon` model results are documented, not machine-readable;
  where they were measured is external (Gemini app / `agy`).

## Provenance

Clones at `work/lazyel-plan/ref/`, heads as in `inventory.tsv` (2026-12-06).
`branches-tags.txt` was produced with `git for-each-ref` and includes every
remote branch and tag with its commit and date. No clone was modified.