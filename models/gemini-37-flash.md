# Gemini 3.7 Flash

Default planner and main coder from 2026-08-14 until the 3.8 switch on 2026-09-04.

## Evidence

- `8c53a0a` (2026-08-14) upgrades the default from 3.6 to 3.7 Flash.
- `1ea506d`, `507ad75` make 3.7 the default main coder and planner.
- `4c6bbc9` AG-first ULW runtime alignment for 3.7.
- `7a529af` adds `test/gemini37-features-multi-dimension.test.mjs` (253 lines).
- 0.6.0 (2026-08-23) ships 35 skills, 15 components, 3 MCP servers, 7 hook
  events / 25 command hooks on this generation.

## What was tested

Feature-by-feature behaviour (the multi-dimension suite), not a paired quality
comparison against 3.6. The suite pins the features the routing and skills rely
on.

## Failure modes recorded in the era

- Windows assumptions in tests (globbing, CRLF, `.cmd` spawn) failed on the probe.
- Skill drift compared byte-for-byte broke on CRLF; now EOL-normalized.
- Hook fan-out: 5 node spawns per prompt, ~50–70 ms each on Apple Silicon.

## Routing position

None after 3.8. It stayed in `availableModels` and fallback chains for a while,
then the catalog moved on.