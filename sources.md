# Sources — what was harvested, from where, and what was left out

Every path is relative to `/Users/me/omp-dori-sandbox` unless it starts
with `/`.

Commit IDs are the repository HEAD or the commit that introduced the file at
harvest time. `sources.sha256` lists the hash of every copied evidence file.

## Repositories

| Repository | Local path | Commit | Use |
|---|---|---|---|
| `owner-org/LAZYANTIGRAVITY` | `work/lazyel-plan/ref/LAZYANTIGRAVITY` | `98e0a25` (2026-11-08) | CHANGELOG, ROADMAP, guard contract, git history |
| LazyNeon core | `work/lazyel-plan/ref/lazyneon` | `5c0514e` (2026-12-02) | routing doc, changelog, git history |
| LazyNeon workspace | `work/lazyel-plan/ref/lazyneon-workspace` | `ea46927` | live-check receipt |
| LazyNeon pixel fork | `work/lazyel-plan/ref/lazyneon-pixel` | `f3e7475` | not harvested separately (pixel bench came from `work/pixelart-bench`) |
| LazyArgon workspace | `work/lazyargon-workspace` | `7a534ed` | guard decisions, live checks |
| Astra bench repos | `work/bench-astra`, `work/bench-astra-s120v3` | `94b9090`, `3995364` | result files and prompts |
| `ezbitbot-boop/lazyneon-history-private` | `/tmp/lazyel-harvest/repos/lazyneon-history-private` | `b945b44` (2026-11-23) | 20-commit core history, 29 tests |
| `ezbitbot-boop/lazyneon-workspace-archive-2` | `/tmp/lazyel-harvest/repos/…` | `4b31431` | R7/R10/R11 workspace test evidence |
| `ezbitbot-boop/lazyneon-workspace-trash-1120` | `/tmp/lazyel-harvest/repos/…` | `a947c59` | compared; differs only by `.mailmap` |
| `ezbitbot-boop/lazyneon-workspace-private-archive` | `/tmp/lazyel-harvest/repos/…` | `ee9a095` | compared; one r7 log differs (path sanitization) |

## Copied verbatim

### LazyAntigravity

| Original | Destination | Note |
|---|---|---|
| `…/LAZYANTIGRAVITY/CHANGELOG.md` | `benches/lazyantigravity-release/CHANGELOG.md` | full release/test record |
| `…/LAZYANTIGRAVITY/ROADMAP.md` | `benches/lazyantigravity-release/ROADMAP.md` | live-session log, open items |
| `…/LAZYANTIGRAVITY/docs/dev/EVIDENCE_VERIFICATION_SUMMARY.md` | `benches/lazyantigravity-release/EVIDENCE_VERIFICATION_SUMMARY.md` | evidence-state contract |

### Verdict B60 / 120

| Original | Destination | Note |
|---|---|---|
| `shared/lazyneon-bench-log.md` | `benches/verdict-b60/bench-log.md` | R1–R9 lab log |
| `shared/crosscheck-lazy-bench-1127.md` | `benches/verdict-b60/crosscheck-1127.md` | independent re-score |
| `work/bench-astra/TASK.md` | `benches/verdict-b60/TASK-b60.md` | 60-case prompt |
| `work/bench-astra/results.jsonl` | `benches/verdict-b60/astra-b60-results.jsonl` | Astra |
| `work/bench-astra-b/results.jsonl` | `benches/verdict-b60/astra-b60b-results.jsonl` | Astra rerun |
| `work/gemini-rerun/set*.json`, `prompt-v2.txt` | `benches/verdict-120/` | case ID lists, prompt |
| `work/bench-astra-s120/results.jsonl` | `benches/verdict-120/astra-s120-results.jsonl` | general-rule run |
| `work/bench-astra-s120v3/results.jsonl` | `benches/verdict-120/astra-s120v3-results.jsonl` | v3-rule run |
| `work/bench-astra-s120/TASK.md`, `…s120v3/TASK.md` | `benches/verdict-120/TASK-*.md` | exact prompts |
| `work/bench-astra-s120v3/CODEX-REPORT.md` | `benches/verdict-120/CODEX-REPORT-s120v3.md` | run report |

### OCR / STT

| Original | Destination |
|---|---|
| `shared/lazyneon-ocrstt/README.md` | `benches/ocr-stt/README-app-set.md` |
| `shared/lazyneon-ocrstt/score_app.py` | `benches/ocr-stt/score_app.py` |
| `shared/lazyneon-ocrstt/truth/ocr.jsonl`, `truth/stt.jsonl` | `benches/ocr-stt/truth-*.jsonl` |
| `shared/lazyargon-assets/README.md` | `benches/ocr-stt/README-assets.md` |
| `shared/lazyargon-assets/ocr-stt-1115/{gen_images,gen_audio,score}.py` | `benches/ocr-stt/` |
| `shared/lazyargon-assets/stt-real-1116/score_real.py` | `benches/ocr-stt/score_real.py` |
| `work/lazy-dummies-v2/truth/ocr-hard.jsonl` | `benches/ocr-stt/truth-ocr-hard.jsonl` |

### Report F12

| Original | Destination |
|---|---|
| `work/lazy-dummies-v2/TAXONOMY.md`, `CALIBRATION.md`, `README.md`, `validator-run-2026-11-29.txt` | `benches/report-f12/` |

### Pixel art

| Original | Destination |
|---|---|
| `shared/pixelart-7models-1130.md` | `benches/pixel-art/` |
| `shared/pixelart-round2/{ranking.md,ranking.json}` | `benches/pixel-art/ranking-round2.*` |
| `shared/pixelart-round3/{ranking.md,ranking.json}` | `benches/pixel-art/ranking-round3.*` |
| `shared/pixelart-text-models-1129.md` | `benches/pixel-art/` |
| `work/pixelart-bench/round2/README.md` | `benches/pixel-art/README-round2.md` |
| `work/pixelart-bench/round3/summary_ko.md` | `benches/pixel-art/summary-round3-ko.md` |
| `work/pixelart-bench/scorer.py`, `gen_cases.py` | `benches/pixel-art/` |
| `work/pixelart-bench/round2/cases.json`, `round3/cases.json` | `benches/pixel-art/cases-*.json` |

### Forensic bench

| Original | Destination |
|---|---|
| `work/forensic-bench/results.json`, `results.md`, `blind_review.md`, `REPORT.md` | `benches/forensic-bench/` |

### App rounds / harness

| Original | Destination |
|---|---|
| `work/lazyel-plan/ref/lazyneon/docs/model-routing.md` | `benches/app-r7-r9/model-routing.md` |
| `shared/lazyneon-summary-1129.md` | `benches/app-r7-r9/` |
| `shared/lazyneon-test-plan-1127.md` | `benches/app-r7-r9/` |
| `shared/omo-ulw-bench-20261127.md` | `benches/omo-ulw/` |
| `shared/gemini-skills/*/SKILL.md` (8 files) | `benches/gemini-app-setup/gemini-skills/` |

### LazyAntigravity branches, tags, PRs and history (second harvest)

| Original | Destination | Note |
|---|---|---|
| `origin/<6 branches>` in the local clone | `benches/lazyantigravity-branches/branches.tsv`, `commit-evidence.txt` | every branch head, date, ahead/behind, full commit bodies |
| `origin/codex/fix-lazyantigravity-release-gates` commits `198f65f`, `904edbf` | `benches/lazyantigravity-branches/release-gate-self-contained.md` | test/tried lists |
| `origin/feat/carbon` diff vs main | `benches/lazyantigravity-branches/feat-carbon.diff` | 26 added lines |
| `gh release view` for 10 tags | `benches/lazyantigravity-releases/v*.md` | verbatim release notes |
| `gh pr list --state all` 8 PRs | `benches/lazyantigravity-prs/all.md`, `index.tsv` | verbatim bodies + index |
| `git log --all -p -- docs scripts/bench-*.mjs components/rules/scripts/bench-codex-rules.mjs` | `benches/lazyantigravity-history/history-docs-bench.patch` | 7 commits, 128 KB |
| README `BENCH_HOOKS` block at `98e0a25` | `benches/lazyantigravity-history/hook-benchmark.md` | measured hook-path table, 2026-09-24 |

### Private archives (second harvest)

| Original | Destination | Note |
|---|---|---|
| `lazyneon-history-private` `CHANGELOG.md` | `benches/lazyneon-history-private/CHANGELOG.md` | 0.3.0 + Unreleased |
| `lazyneon-history-private` `docs/model-routing.md` | `benches/lazyneon-history-private/model-routing.md` | 11-23 version; public 12-02 is a superset |
| its `git log` (20 commits, full bodies) | `benches/lazyneon-history-private/git-log.txt` | adv-r1…r13 |
| its `test/*.test.mjs` names | `benches/lazyneon-history-private/test-inventory.txt` | 29 test files |
| workspace `docs/review/RESULTS.md`, `LIVE-CHECKS.md` | `benches/lazyneon-workspace-archives/` | 0.1.0 review receipt |
| workspace `docs/review/r7-test-results/*` (except 24 MB file) | `benches/lazyneon-workspace-archives/r7/` | mutation summary, raw logs, restored runs |
| workspace `docs/review/r10-test-results/*`, r10/r11 docs | `benches/lazyneon-workspace-archives/r10/`, root | 1227 passed, 608 passed |
| workspace `docs/review/{node,python}-final.txt`, `python-safe-mixed.txt`, `skill-status.json`, `deleted-test-cases.json` | `benches/lazyneon-workspace-archives/` | raw tails and classifications |
| workspace `test/fixtures/eval/` (47 files) | `benches/lazyneon-workspace-archives/eval/` | synthetic app-test corpus + answer key |

### Fleet clones (second full-clone set)

All 15 repos at `work/lazyel-plan/ref/` were inventoried read-only. Per-repo HEAD,
branch/tag refs and test counts are in `benches/fleet/`.

| Original | Destination | Note |
|---|---|---|
| `lazyargon/docs/model-routing.md` | `benches/fleet/lazyargon/model-routing.md` | original Argon measurement tables (145 lines) |
| `lazyforensic/CHANGELOG.md` | `benches/fleet/lazyforensic/CHANGELOG.md` | D17/D21/D24 review rounds, 1.7.2 fixes (53 KB) |
| `lazyothers/CHANGELOG.md` | `benches/fleet/lazyothers/CHANGELOG.md` | test runner + release history |
| `lazyneon-pixel/CHANGELOG.md` | `benches/fleet/lazyneon-pixel/CHANGELOG.md` | offline synthetic suite note |
| `lazyagentic/enforced/mcp/lint-rules/eval/corpus.jsonl` | `benches/fleet/lazyagentic/corpus.jsonl` | 72-case lint-rule eval corpus |
| `lazyothers/tests/fixtures.json` | `benches/fleet/lazyothers/fixtures.json` | synthetic Korean writing fixtures |
| `*/test*` file names (10 repos) | `benches/fleet/<repo>/test-inventory.txt` | test inventory |
| all remote branches and tags | `benches/fleet/branches-tags.txt` | 116 refs with commit + date |
| repo HEADs | `benches/fleet/inventory.tsv` | branch/tag counts |

### Summarised, not copied

| Original | Why summarised | Where it lands |
|---|---|---|
| `…/LAZYANTIGRAVITY/model-catalog.json` | 641 lines; routing profile data | `models/`, decisions |
| `…/LAZYANTIGRAVITY/docs/plans/insane-search-v2.md` | plan, not a result | `benches/lazyantigravity-release/README.md` |
| `…/LAZYANTIGRAVITY/docs/dev/EVIDENCE_VERIFICATION_PATCH.patch` | code patch | `decisions/ulw-evidence-contract.md` |
| `…/LAZYANTIGRAVITY/{hooks,skills,agents,test,components}` | source tree, not test output | decisions, timeline |
| LazyNeon `CHANGELOG.md` | release notes, cited | `timeline/lazyneon-gemini4-neon.md` |
| LazyNeon `docs/measurement.md` | measurement protocol | this page, timeline |
| `work/lazyargon-workspace/LIVE-CHECKS.md` | synthetic case-mode receipts | `timeline/lazyargon-gemini4-argon.md` |
| `shared/lazyneon-vs-lazyargon.md` | structure comparison, 2026-11-20 | `timeline/lazyneon-gemini4-neon.md` |
| `shared/carbon-vs-argon-web-20261115.md` | third-party/anecdotal survey | `models/argon.md`, `models/carbon.md` |
| `shared/carbon-argon-effort-work-20261115.md` | same, effort-level table | same |
| `shared/carbon-argon-guide-20261115.md` | same, guide | same |
| `shared/gemini-local-options-20261127.md` | account-specific status + public capability survey | `benches/gemini-app-setup/README.md` (capability facts only) |
| `shared/pixelart-sol-super-1129.md` | single-model note | `models/fable-sol.md` |
| `shared/lazyneon-astra-verify-1120.md` | code review, not a model test | not used as evidence |
| `shared/lazyneon-d33-review-codex.md` | code review (553 tests pass) | not used; review, not a bench |
| `shared/lazyneon-pr9-review.md`, `lazyneon-public-review.md`, `lazyneon-review2-oracle.md`, `lazyneon-ws-improvements-20261120.md` | code review | not used |
| `work/lazyel-plan/ref/lazy-agy-watch-snapshot.json` | runtime snapshot | excluded |
| `shared/ai-setups-community-1128.md` | community survey | excluded (not a test) |

## Excluded

| Path | Reason |
|---|---|
| `work/lazyel-plan/ref/lazyneon/docs/argon-field-notes.md` | contains local real-case session observations (client forensic work, case IDs, evidence details). The public-source synthesis is summarised in `timeline/lazyargon-gemini4-argon.md`; the local case content is not copied. |
| `shared/pixelart-contact/*.png`, `all-8.jpg` | binary contact sheets; the round-1 markdown has the numbers |
| `work/pixelart-bench/{runs,logs,batches}`, `shared/pixelart-round2|3/*.png`, `gif/` | model outputs/images; >2 MB and not needed to reproduce the score |
| `work/forensic-bench/cases/*` (~322 MB) | synthetic but large; not needed for the reported facts |
| `work/lazy-dummies-v2/{data,scenes,chart,layout,method,rules,.venv}` (~138 MB) | generated fixtures and a venv; generators/README retained |
| `work/bench-astra*/{cases,logs,.git}` | case trees and runner logs; results kept |
| `work/gemini-rerun` outputs/caches | only case lists and prompt kept |
| `work/pixelart-bench/.venv` | virtualenv |
| model caches, `node_modules`, pycache, `.git` objects | never copied |
| `shared/gemini-skills.zip`, `gemini-skills-stt-ocr.zip` | archives; unpacked skill text copied |
| `work/lazyargon-live-backup-20261113/{base.txt,tracked.patch,untracked}` | local backup of a working tree, no test results |
| `work/lazyanon*`, `moonshot-*`, `speed-*` | outside the Lazy-series scope of this brief |
| `lazyneon-workspace-*/docs/review/r7-test-results/medium-6-mutation.txt` | 24,034,225 B (>2 MB). Its result is in `summary.json`. |
| `lazyneon-workspace-*/docs/review/deleted-files.json`, `deletion-reference-audit.json` | removal inventory, not test evidence |
| `/tmp/lazyel-harvest/repos/*/.git`, `node_modules`, `dist`, caches | clone internals; only evidence files copied |
| `lazyneon-history-private/docs/argon-field-notes.md` | same real-case field notes as the main exclusion; not copied |
| `lazyforensic/examples/nps-2009-canon2/` and other case samples | court/forensic evidence sample; synthetic provenance not verified, so excluded |
| `lazyneon-pixel` and `lazyradar` data snapshots | public metrics / non-test data; left in place |

## Missing / unverified

| Item | Status |
|---|---|
| "Krypton bench plan" | **not found.** `rg -i krypton` over `shared/` and `work/lazyel-plan/` returned nothing. Not guessed. |
| `v0.4.0` release notes | Tag `9d6c3fe` exists but has **no GitHub release** (404; release list omits it). Tag date 2026-06-10 precedes `v0.1.0` (2026-07-05) — recorded as an anomaly. |
| Full `git log --all` source/test diffs | The history harvest was limited to `docs/`, `scripts/bench-*.mjs` and the codex-rules bench, per the brief. Branch test claims come from commit/PR bodies, not reruns. |
| LazyArgon core repository | Not present as a separate clone in the searched paths; measurements come from `shared/` write-ups and `lazyargon-workspace`. |
| B60 / 120 / F12 raw corpora | Live in private paths (`~/lazy-test-dummies`, `~/.dori`); not copied. Results and prompts are retained. |
| `b60b` prompt change | The lab log says the prompt changed but not how. Recorded as unknown. |
| Some workspace guard commits (2026-11-02/03 hardening) | Workspace history exists; individual commit attribution for every hardening is not recorded here. |

## Licensing

This is a private archive. Copied content remains under its original license:

- LAZYANTIGRAVITY: all rights reserved (MIT was removed on 2026-11-04).
- LazyNeon: MIT with listed exceptions.
- LazyArgon workspace: MIT (fork of `owner-org`), with its NOTICE.
- Zeroth-Korean / OpenSLR SLR40: CC BY 4.0, Zeroth Project (Lucas Jo @Atlas
  Guide, Wonkyum Lee @Gridspace). Only truth labels derived from it are copied;
  audio is not.
- Pixel-art generated assets and dummy corpora: synthetic, generated in-house.

## Verification of this harvest

- Every copied file is ≤ 2 MB; no binaries except 3 tiny (64×64) PNG fixtures in
  the synthetic eval corpus.
- The four private repos were cloned into `/tmp/lazyel-harvest/repos`; no branch
  was checked out, nothing was pushed or written back. `gh` was used read-only
  (`release view`, `pr list`).
- Phone numbers and RRNs in fixtures are generated (`gen_ocr_hard.py` uses
  `rng.randint`; RRN checksums are intentionally invalid). No real person's
  contact data is included.
- Secret scan before each commit: see the report and `sources.sha256`.
- Original directories were read-only; nothing was written outside
  `work/lazyel-lab` and `/tmp/lazyel-harvest`.