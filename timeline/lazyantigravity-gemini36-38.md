# LazyAntigravity — Gemini 3.6 → 3.8 (2026-08-14 → 2026-11-08)

Repository: `owner-org/LAZYANTIGRAVITY`, HEAD `98e0a25` (2026-11-08).

## What this era tested

Model-default migration (3.6 → 3.7 → 3.8), the skill/hook surface, the ULW
evidence contract, and Windows. This is where the repo starts recording real
session results instead of only feature claims.

## Chronology

| Date | Commit | Change | Evidence |
|---|---|---|---|
| 2026-08-14 | `8c53a0a` | Gemini 3.6 Flash → 3.7 Flash | commit |
| 2026-08-14 | `1ea506d`, `507ad75` | 3.7 Flash becomes default main coder and planner | commit |
| 2026-08-14 | `4c6bbc9` | AG-first ULW runtime alignment for 3.7 Flash | commit |
| 2026-08-14 | `6b6bb8f`, `7b02cef` | rebrand to LazyAntigravity, v0.3.7/0.3.8 | commit |
| 2026-08-15 | `7a529af` | `test/gemini37-features-multi-dimension.test.mjs` (253 lines) | test suite |
| 2026-08-23 | — | 0.6.0: 35 skills, 15 components, 3 MCP servers, 7 hook events / 25 hooks | `CHANGELOG.md` |
| 2026-08-29 | — | 0.7.0: live real-session log, 8 scenarios PASS; skill surface 35 → 12 (+2 aliases); `npm run bench` added | `ROADMAP.md` |
| 2026-08-30 | — | acceptance suite 16/16 in isolated `/tmp`; external review scores code 8, architecture 8, tests 8.5, docs 8.5, security 7.5 | `ROADMAP.md` |
| 2026-08-31 | — | research-mcp (6th server) PASS: web_read, web_search, fetch_json, network gate | `ROADMAP.md` |
| 2026-09-03 | `bdc1470` | 3.8 Flash context budget and catalog tiers | commit |
| 2026-09-04 | `9d7c837` | session default retargeted to 3.8 Flash | commit |
| 2026-09-27 | `bcc0c64` | `awt-guard`: capability claims need execution evidence | commit |
| 2026-09-27 | `e6af0fb` | claim-evidence enforcement + skills-tree audit | commit |
| 2026-10-03 | `a2c4bdf` | Claude Opus/Sonnet 5.5 tiers; session-neutral routing (0.7.1) | commit |
| 2026-10-03 | `af42793` | switchable model profiles with pending Argon profile (0.8.0) | commit |
| 2026-10-03 | `ffc150d` | 0.9.0 release, dead code removed | commit |
| 2026-10-14 | `27387d9` | Gemini 4 Argon profile activated; redundant skills/hooks pruned | commit |
| 2026-11-04 | `3a97efa`, `978f600` | MIT removed, all-rights-reserved notice | commit |
| 2026-11-08 | `98e0a25` | gpt-oss-120b dropped before Antigravity's 2026-11-02 removal | commit |

## Measured results that exist

### Real-session validation (Antigravity + 3.8 Flash, production repo)

From `ROADMAP.md`, all PASS:

| Date | Feature | Result |
|---|---|---|
| 08-29 | quick-lane bypass | direct repo answer |
| 08-29 | `/ulw` evidence loop, single goal | checkpoint complete with verifying contract |
| 08-29 | memory remember/search | PASS |
| 08-29 | session-tree snapshot | PASS |
| 08-29 | session-tree fork rollback | unsafe write restored; removal proven on disk |
| 08-29 | consensus host transport | 4 personas → aggregate = consensus_passed |
| 08-30 | orchestration layer, 8 phases | PASS; one real defect found (cheat sheet self-audit path) |
| 08-30 | orchestration re-run, fresh `/tmp` | 16 items reproduced identically |

### Release gates

- 0.7.0 acceptance: 16/16 PASS, isolated `/tmp`.
- Component suites: 15/15 on Windows after the `windows-probe` job became
  blocking.
- `npm run bench` replaced performance claims with measurements (ast-index
  lookups, daemon round-trip, hook pipeline).
- Ledger append benchmark: 13 → 61 ms/append growth removed; after the fix
  9.85/8.98/8.84/8.56 ms at 100/400/800/1200 events.

## What the tests fixed

- **Skill surface consolidation** (35 → 12): component manuals moved into
  component READMEs; workflow skills preserved as `references/`.
- **Hook fan-out cost** was measured (5 node spawns per prompt, ~50–70 ms each on
  Apple Silicon) and left as an open item, not hand-waved.
- **Windows** moved from `continue-on-error` to blocking after four failures were
  fixed (CRLF, ENOENT, `.cmd`, path comparison).
- **Model-default drift**: each generation switch came with catalog, budget and
  routing edits plus tests (`aggregate-model-catalog`, profile drift checks).

## Tags, PRs and branches

- `v0.1.0` (2026-07-05) is the first tag; `v0.3.2`–`v0.3.9` are nine releases on
  2026-08-14. Their test counts: 124 pass / 0 fail / 3 skipped (0.3.4–0.3.7), 126
  (0.3.8); 0.3.9 records a test plan instead of a count.
- PR #1 merged the Antigravity-first branch on 2026-08-14 with "113 tests pass".
- `v0.7.0` (2026-09-16) reports 328 unit tests, 35 vitest suites, 15 component
  suites.
- Open branches/PRs carry the later history: harness adoptions (347/0, 342/0),
  hypercore (350 → 358, 2 pre-existing failures), Carbon catalog (8/8).
- Tag `v0.4.0` exists but has no GitHub release and points at a pre-baseline
  commit (2026-06-10) — an anomaly, not a missing file.

Evidence: `benches/lazyantigravity-releases/`, `benches/lazyantigravity-prs/`,
`benches/lazyantigravity-branches/`.

## Limits

- The 3.7 suite tests feature behaviour, not comparative quality against 3.6.
- The 0.7.0 live log is a scenario checklist (PASS/FAIL), not a scored benchmark.
- External review scores are one reviewer's judgment, not a measurement.

## Sources

- `benches/lazyantigravity-release/CHANGELOG.md`, `ROADMAP.md`
- `benches/lazyantigravity-release/EVIDENCE_VERIFICATION_SUMMARY.md`