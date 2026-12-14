# Gemini 3.5 Flash

Target of the first LazyAntigravity build (2026-06).

## Evidence in this archive

- Commit `e304e4e` "docs: Gemini 3.5 Flash 최적화 스펙으로 README 전면 갱신".
- Commit `96fed0f` "README renewed with premium assets optimized for Gemini 3.5
  Flash".
- The repo at the end of June advertises 26 skills and Antigravity tool-surface
  adaptation; `a24720a` adapted all skills and hooks to the host.
- A later opt-in media backend uses `gemini-3.5-transcribe` (not the same model).

## What was actually tested

Host compatibility: skill loading, hook payloads, tool aliases, the ULW loop and
test-suite alignment. No scored benchmark for 3.5 survives; the README statement
is a design target.

## Failure modes recorded later (host-level, may span 3.5/3.7)

- Hooks must match Antigravity's write/shell aliases (`write_file`,
  `WriteToFile`, `execute_command`); a generic matcher misses them.
- Session UI model cannot be rewritten by the plugin (`canTierRoute`,
  `hostEnforced=false`).
- Rule files above the token budget are dropped whole, not truncated.

## Routing position

None. Superseded by 3.7 and 3.8. Kept for chronology: this is where the skill and
hook surface was carved.