# LazyAntigravity release + acceptance evidence (2026-06 → 11-08)

This directory holds the two records that survive for the Antigravity era:
`CHANGELOG.md` (feature-by-feature, with what was tested) and `ROADMAP.md`
(real-session validation log and acceptance suites).

## Releases

| Version | Date | Headline | Evidence |
|---|---|---|---|
| 0.6.0 | 2026-08-23 | 35 skills, 15 components, 3 MCP servers, 7 hook events / 25 command hooks | CHANGELOG |
| 0.7.0 | 2026-08-29 | skill surface 35 → 12 (+2 aliases); benchmarks replace perf claims; Windows blocking | CHANGELOG, ROADMAP |
| 0.7.1 | 2026-10-03 | Claude Opus/Sonnet 5.5 tiers, session-neutral routing | CHANGELOG |
| 0.8.0 | 2026-10-03 | switchable model profiles; pending Argon profile; profile drift checks | CHANGELOG |
| 0.9.0 | 2026-10-03/04 | dead code removal (OMO mirror, dormant Codex scripts, deprecated skills) | CHANGELOG |
| post-0.9.0 | 2026-10-14 | Argon profile activated; redundant skills/hooks pruned | commit `27387d9` |
| post-0.9.0 | 2026-11-08 | gpt-oss-120b dropped ahead of removal | commit `98e0a25` |

## Acceptance evidence

- **0.7.0 live session:** 8 scenario rows PASS (quick-lane, evidence loop, memory,
  session-tree snapshot and fork rollback, consensus transport).
- **Orchestration, 8 phases:** PASS, then reproduced on a fresh `/tmp` (16 items
  identical). One real defect found: the cheat sheet advertised a nonexistent
  self-audit path.
- **Acceptance suite 2026-08-30:** 16/16 PASS in isolated `/tmp`.
- **External review:** code 8, architecture 8, tests 8.5, docs 8.5, security 7.5;
  four findings confirmed and repaired.
- **Windows:** `test:components` 15/15; `windows-probe` became blocking.
- **Benchmarks:** ast-index lookups, daemon round-trip, hook pipeline;
  ledger append 13 → 61 ms growth removed (after: ~9 ms flat at 100–1200 events).

## Guard pack (canonical: lazyforensic, version 1.0.0)

| Guard | Test that justified it | File |
|---|---|---|
| `stop_claim_guard.mjs` | circular "100% 전수 일치" self-audit | `decisions/stop-claim-guard.md` |
| `markdown_structure_guard.mjs` | generation-time content stripping | `decisions/markdown-structure-guard.md` |
| `coverage_audit.mjs` | audit against its own keyword list | `decisions/coverage-audit.md` |

14 node tests cover block/pass/short-circuit/payload-degrade paths.

## Files

- `CHANGELOG.md` — verbatim, HEAD `98e0a25`.
- `ROADMAP.md` — verbatim, includes the live log and open items.
- `EVIDENCE_VERIFICATION_SUMMARY.md` — the evidence-state contract
  (`verified` / `partial` / `not_checked` / `inference`) that the ULW loop and
  active-learning promotion enforce.

## Limits

The live log is a PASS/FAIL checklist, not a scored benchmark. No paired
3.5/3.7/3.8 quality comparison exists.