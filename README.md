# Lazy test-results archive

Evidence behind the Lazy-series hooks, skills and model routing. Each entry ties a
change to the test that justified it, with dates and the repository commit where
the change landed.

Nothing here is a claim of current performance. The numbers are the measurements
that were taken at the time, on synthetic corpora, mostly outside the Antigravity
host (Gemini desktop app Task mode or `agy` CLI). Small samples and one run per
case are normal; each bench page states its limits.

## What this is

- **Scope:** LazyAntigravity (Gemini 3.5 → 3.8, Claude 5.5), LazyArgon (Gemini 4
  Argon/Carbon), LazyNeon (Gemini 4 Neon/Hydrogen/Carbon), plus comparison models
  (GPT-6.2 Astra, Claude Opus 5.5, Fable, Sol).
- **Contents:** verbatim copies of small result files (JSONL/JSON/CSV/MD), grader
  and corpus-generator scripts, plus written summaries of larger runs.
- **Not included:** real case data, model caches, virtualenvs, `node_modules`,
  images/audio corpora, and repository source trees. See `sources.md` for every
  file considered and why it is copied, summarised or excluded.
- **Data rule:** every copied corpus is synthetic, generated, or public
  (OpenSLR Zeroth-Korean, CC BY 4.0). Files whose provenance could not be
  verified were excluded.

## Layout

```
README.md      this file, timeline and index
timeline/      one page per era: what was being tested and what it changed
benches/       one directory per benchmark: README, results, grader, limits
decisions/     one page per hook/skill/routing decision, linked to its bench
models/        per-model notes: strengths, failure modes, measured numbers
sources.md     every harvested file: original path, commit, copied/summarised/excluded
sources.sha256 sha256 of every copied evidence file
```

## Timeline

Dates are the run date (or the commit date when no run date survives).

| Date | Era | Models | Test | Headline | Where |
|---|---|---|---|---|---|
| 2026-06-12 | LazyAntigravity 3.5 | Gemini 3.5 Flash | initial build | plugin scaffold committed | `timeline/lazyantigravity-gemini35.md` |
| 2026-06-25/26 | 3.5 Flash | Gemini 3.5 Flash | README/skill adaptation | 26 skills, Antigravity tool surface, 4 "performance potential" features; no pass rates recorded | `timeline/lazyantigravity-gemini35.md` |
| 2026-06-27 | release gates | Gemini 3.5 Flash | branch `codex/fix-lazyantigravity-release-gates` | self-contained clone/pack: npm test, build, lsp, ulw-loop, audit, pack smoke | `benches/lazyantigravity-branches/` |
| 2026-07-05 | v0.1.0 | — | first tagged release | OSS baseline | `benches/lazyantigravity-releases/` |
| 2026-08-14 | 3.6 → 3.7 | Gemini 3.7 Flash | rebrand + default model switch | 3.7 Flash becomes planner and main coder | `timeline/lazyantigravity-gemini36-38.md` |
| 2026-08-14 | v0.3.2 → v0.3.9 | Gemini 3.7 Flash | nine tagged releases | root tests 124 pass / 0 fail / 3 skipped, then 126; v0.3.9 test plan checked | `benches/lazyantigravity-releases/` |
| 2026-08-15 | 3.7 | Gemini 3.7 Flash | multi-dimension feature suite | 253-line suite added; feature claims tested one by one | `timeline/lazyantigravity-gemini36-38.md` |
| 2026-08-22 | PR #1 | Gemini 3.7 Flash | merged Antigravity-first branch | 113 tests pass; aggregated tests made 3.7-aware | `benches/lazyantigravity-prs/` |
| 2026-08-23 | 0.6.0 | 3.7 Flash | release | 35 skills, 15 components, 3 MCP servers, 7 hook events / 25 hooks | `benches/lazyantigravity-release/` |
| 2026-08-29 | 0.7.0 | 3.8 Flash | live real-session log | 8 scenario rows PASS; skill surface cut 35 → 12 (+2 aliases); benchmark script replaces perf claims | `timeline/lazyantigravity-gemini36-38.md` |
| 2026-08-30 | 0.7.0 | 3.8 Flash | acceptance suite, isolated `/tmp` | 16/16 PASS; external review 8/8/8.5/8.5/7.5; component suites 15/15 on Windows | `benches/lazyantigravity-release/` |
| 2026-08-31 | research-mcp | 3.8 Flash | 6th MCP server | web_read/search/fetch_json PASS behind network gate | `benches/lazyantigravity-release/` |
| 2026-09-03/04 | 3.8 | Gemini 3.8 Flash | context budget + catalog | session default retargeted to 3.8 Flash | `timeline/lazyantigravity-gemini36-38.md` |
| 2026-09-16/17 | v0.7.0 | Gemini 3.8 Flash | tagged release | 328 unit tests, 35 vitest suites, 15 component suites passing | `benches/lazyantigravity-releases/` |
| 2026-09-24 | hook bench | Node 24.19.0 win32 | measured hook paths | p50 0.5–2.6 µs/call; table written by the bench script | `benches/lazyantigravity-history/` |
| 2026-09-27 | claim evidence | 3.8 Flash | capability-claim guard | `awt-guard` requires execution evidence before "verified" claims | `decisions/stop-claim-guard.md` |
| 2026-10-03 | 0.8.0 / 0.9.0 | 3.8 + Claude 5.5 | model profiles | switchable profiles, pending Argon profile; Claude 4.6 → 5.5 | `decisions/model-profile-switching.md` |
| 2026-10-09..11-03 | Argon field use | Argon | field notes (public sources) | 60 s cutoff, compaction ID drift, rules-file budget 118,908 B → nothing injected | `timeline/lazyargon-gemini4-argon.md` |
| 2026-10-14 | Argon profile | Gemini 4 Argon | profile activation | Argon profile active; redundant skills/hooks pruned | `decisions/argon-profile-activation.md` |
| 2026-10-21 | harness branch | Gemini 3.8 Flash | `feat/harness-adoptions-2026-10` (PR #5) | 347 pass / 0 fail; 342/0; components 15/15 | `benches/lazyantigravity-branches/` |
| 2026-11-08 | CI fixes | — | PRs #6–#8 | `npm test` 340/0; 304 files static check; Windows CRLF/`.cmd` fixes | `benches/lazyantigravity-prs/` |
| 2026-11-10/11 | hypercore / carbon | Gemini 3.8 Flash | PRs #9–#11 (open) | node:test 350 → 358 (2 pre-existing failures), vitest 35/35; Carbon catalog 8/8 | `benches/lazyantigravity-branches/` |
| 2026-11-13 | LazyArgon | Argon high, Carbon high, Hydrogen high | 100-case verdict + implementation arms | Argon 72/100, Hydrogen 65, Carbon 62 (14 timeouts); every F13 arm 5/5 | `benches/verdict-120/`, `benches/implementation-arms/` |
| 2026-11-14 | LazyArgon | Argon high, Carbon high | forensic-bench, 10 tasks | Argon 55/62 facts, Carbon 60/62 valid facts (Task 10 invalid) | `benches/forensic-bench/` |
| 2026-11-15 | LazyArgon | Argon med/high, Carbon med | 41 hard verdict cases | Argon medium = high 22/41, 14 s vs 42 s, 52k vs 207k output tokens | `benches/verdict-120/` |
| 2026-11-16 | LazyArgon | 3.8 Flash, Argon, Hydrogen | OCR 30 / STT 20 + 13 real | OCR CER 0.0%; STT natural CER 0.0–0.3%; Hydrogen not better for Korean | `benches/ocr-stt/` |
| 2026-11-20 | LazyNeon 0.2 | Neon, Hydrogen | routing rewrite | Neon owns gates, Hydrogen executes, Argon removed from routing | `decisions/neon-gate-routing.md` |
| 2026-11-20/23 | LazyNeon history | Neon/Hydrogen | private core history | 20 commits, adv-r1…r13; 29 test files; local CI Node 20–25 | `benches/lazyneon-history-private/` |
| 2026-11-20 | Neon workspace | Argon high (live) | R7 mutation, R10 balancing, R11 validation | R7 156 passed + 5 mutants killed; R10 1227 passed / 1114 subtests; R11 608 passed | `benches/lazyneon-workspace-archives/` |
| 2026-11-26 | LazyNeon | Neon, Carbon, Hydrogen | model-docs reconciliation | 512K in-Antigravity Neon, Carbon medium long-context fallback, no Flash-Lite; no subagent reaches Neon | `decisions/carbon-long-context.md` |
| 2026-11-27 | LazyNeon | Neon, Carbon, Hydrogen, Astra | B60 dummy verdict baseline | 50–52/60; crosscheck: 9/10 misses are ambiguous flag→fail, 1 model error | `benches/verdict-b60/` |
| 2026-11-27 | LazyNeon | Neon, Astra | 120 unseen verdict cases, R1–R4 | rule v3: 101 → 107/120 (Neon), 99 → 107 (Astra), 0 missed fails | `benches/verdict-120/`, `decisions/sensitive-check-v3.md` |
| 2026-11-27 | harness | Claude Sonnet 5.5 | plain omp vs ulw vs omo vs dori, 5 runs | all 5/5; ulw 44k tokens vs plain 57k; omo/dori 1.5–1.9× tokens, 3.4× RSS | `benches/omo-ulw/` |
| 2026-11-27..29 | LazyNeon app rounds | Neon, Hydrogen, Carbon | R7 hard tasks, R8 hard OCR, R9 adversarial review, R6 F12 | plan→execute 13/13 vs 11/13 alone; OCR 0.0/0.0/1.1%; review 4/4 vs 3/4 | `benches/app-r7-r9/` |
| 2026-11-30 | pixel-art round 1 | 7 models + Sol+super | 24 synthetic pixel-art tasks | Hydrogen and Sol 24/24; Neon 23; Carbon/Opus 21–22 | `benches/pixel-art/` |
| 2026-11-30..12-01 | pixel-art rounds 2–3 | 10 participants | 6 quality cases, blind pairwise | Neon→Carbon fix 82.5 vs Neon 74.0; critique-only route 71.0 rejected | `benches/pixel-art/`, `decisions/pixel-art-two-stage.md` |
| 2026-12-02 | LazyNeon | Neon/Carbon | token-cut rules | rule 17 adopted from a secondary source, marked unmeasured; no number used as evidence | `decisions/token-saving-rule-17.md` |

## Fleet harvest — all 15 repositories

Full clones of every Lazy repo were supplied at `work/lazyel-plan/ref/`
(`LAZYANTIGRAVITY`, `lazyargon`, `lazyargon-workspace`, `lazyneon`,
`lazyneon-workspace`, `lazyneon-pixel`, the four private Neon repos, `lazyothers`,
`lazydiagram`, `lazyagentic`, `lazyforensic`, `lazyradar`). Read-only harvest:
per-repo HEAD, 116 branches/tags, test-file counts, copied evidence and
exclusions are in `benches/fleet/README.md`.

## How a claim maps to a decision

Each page under `decisions/` answers four questions: what changed, which test
justified it, when, and at which commit. Where a decision has no measurement, the
page says so and names the assumption.

## Reading the numbers

- `n` is per-case runs. Almost every model test is one run per case, so a 1–2 case
  gap is noise.
- Judges in the pixel-art rounds are also entrants; the agreement (κ = 0.35) is low.
- Gemini-app rounds ran in Task mode at the app's default thinking level. They are
  evidence for rule text and app behaviour, not for `/ulw` host tiers.
- The three Flash generations (3.5/3.7/3.8) have no paired benchmark; the repo
  chronology is the evidence for "carved by tests", not a score table.