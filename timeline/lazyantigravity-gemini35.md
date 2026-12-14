# LazyAntigravity — Gemini 3.5 Flash era (2026-06-12 → 2026-08-13)

Repository: `owner-org/LAZYANTIGRAVITY` (local clone
`work/lazyel-plan/ref/LAZYANTIGRAVITY`, HEAD `98e0a25`, 2026-11-08).

## What this era tested

The plugin was built against the Antigravity host and Gemini 3.5 Flash: tool
surface names, hook payloads, skill loading, the ULW loop, and the bundled MCP
servers. No pass-rate table survives for 3.5 itself. The evidence is the commit
sequence and the release notes, not scores.

## Chronology

| Date | Commit | Change | Evidence type |
|---|---|---|---|
| 2026-06-12 | `a042fb6` | initial commit of the lazyantigravity plugin | commit |
| 2026-06-17 | `92812b8` | local ULW usage guide | commit |
| 2026-06-22 | `55e7794` | skills synced and tests adapted for standalone compatibility | commit + test suite |
| 2026-06-24 | `56f4a17` | `ulw-research`, `ultimate-browsing` skills | commit |
| 2026-06-25 | `a24720a` | `ast-grep`, `spec-interview`; all skills and hooks adapted to Antigravity | commit |
| 2026-06-26 | `96fed0f`, `e304e4e` | README renewed "optimized for Gemini 3.5 Flash" | commit |
| 2026-06-26 | `efff22b` | four "Gemini performance potential" features | commit |
| 2026-06-26 | `6059c68` | omo 4.13.0 alignment and test-suite alignment | commit |
| 2026-06-26 | `1f45fd2` | README overhaul: Antigravity platform, all models, 26 skills | commit |
| 2026-06-27 | `94e450d` | skill-gen (dynamic skill generator) | commit |
| 2026-06-27 | `2a67479` | conditional rules-sync preprocessor + watch mode with unit tests | commit + tests |
| 2026-07-25 | `540142d` | work-supervisor: four HN-weakness-driven modules | commit |

## What the tests fixed

- **Host tool names, not generic names.** Skills were rewritten for Antigravity's
  `invoke_subagent`, `write_to_file`, `execute_command` aliases; the component
  hook matchers later had to add the same aliases
  (`CHANGELOG.md`, "aggregate hook mirror").
- **Skill count and surface.** The README at the end of the era advertises 26
  skills. That number is the starting point for the 35-skill 0.6.0 release and the
  35 → 12 consolidation in 0.7.0.
- **Tests exist for behaviour changes.** `test/` was already the enforcement
  point (`npm test`, component suites), which is why later cuts could be made
  without dropping coverage.

## Branches and the first tag

- `codex/fix-lazyantigravity-release-gates` (2026-06-27) is the self-contained
  clone/pack branch: `npm test`, build, lsp test/check, ulw-loop test, audit,
  `npm pack --dry-run`, and a clean-copy packed-consumer smoke. Not tested: live
  GUI, native Windows Git Bash.
- `v0.1.0` (2026-07-05) is the first tagged baseline.
- Evidence: `benches/lazyantigravity-branches/`,
  `benches/lazyantigravity-releases/`.

## Limits

- No dated benchmark table for 3.5 Flash. The "optimized for 3.5" claim is a
  design target in the README, not a measured comparison.
- Dates are commit dates. The original test session dates are not preserved.

## Sources

- `benches/lazyantigravity-release/CHANGELOG.md`
- `benches/lazyantigravity-release/ROADMAP.md`
- `git log` at `98e0a25` (see `sources.md`)