# lazyneon-history-private — LazyNeon core history (2026-11-20 → 11-23)

Cloned read-only to `/tmp/lazyel-harvest/repos/lazyneon-history-private`.
Head `b945b44` (2026-11-23), 20 commits, repository size 46 MB (skills/dist
included; no `node_modules`).

This is the private history that starts with the 0.2.0 import and records the
adversarial-review fix series `adv-r1 … adv-r13`.

## Commits

Full messages in `git-log.txt`. The sequence:

| Commit | Subject |
|---|---|
| `7667f35` | import LazyNeon 0.2.0 tree (from LazyArgon lineage, MIT) — fresh history |
| `1902caf` | LazyNeon 0.3.0 — independent core, gate enforcement, review fixes |
| `5899bd1` | adv-r1: gate tiers, unknown-model honesty, stop-guard evidence |
| `63b3dde` | adv-r3: fresh-install issues, symlink-safe checks, smoke counts |
| `4e18b95` | adv-r2: MCP write tools covered by write guards |
| `731a37b` | adv-r6: PreToolUse prints `{}` when allowing |
| `a0164d5` | adv-r7: no-probe test via stubs; each proven against its mutation |
| `4680746` | adv-r5: doctor verifies hook wiring; write limits on nested writes |
| `34d7507` | adv-r8: escaped untrusted excerpts, SSRF normalization, size limits |
| `8a77823` | adv-r9: one model-env order; npm test on Node 20–25 |
| `5e95de6` | adv-r10: ordinary requests proceed at sufficient Neon tier |
| `54c0111` | adv-r11: Neon high/unknown sessions proceed or delegate with notice |
| `8325758` | adv-r12: classifier never blocks on stdin; write limit covers dd/sed |
| `5957180` | neon: thinking-level economy, Hydrogen claims verified by Neon |
| `ca8031e` | legacy-port: Hydrogen acceptance contract, xhigh promotion, handoff |
| `ef17ac9` | adv-r13: per-receipt worker evidence, usage guard warn-only |
| `25b2ed2`, `1538a60` | write_chunk_guard EPIPE fix + merge |
| `8d5a3ce`, `b945b44` | local CI on this Mac replaces disabled Actions + merge |

## Test evidence

- **29 test files** (`test/*.test.mjs`), listed in `test-inventory.txt`:
  `r1-regressions`, `r3-core`, `r3-mcp-dispatch`, `r6-pre-tool-use`,
  `r6-oracle-core`, `r8-security`, `r9-core`, `r10-core`, `r11-core`,
  `r12-core`, `r13-core`, `claims_gate`, `hooks`, `hooks-guards`,
  `markdown_guard_suite`, `session_start`, `session_start_selfupdate`,
  `classify-task`, `doctor`, `independence`, `first-verification`, `codegraph`,
  `diagram_templates`, `legacy-adapt`, `lsp_calibrate`, `neon-additions`,
  `radar_tui`, `gates_and_stats`, `write-chunk-guard-stdin`.
- `scripts/ci-local.sh` runs the disabled `core-tests.yml` matrix on this Mac for
  Node 20–25, with Python 3.12; `test:first` is the Node-only subset. The result
  is a PASS/FAIL summary and a non-zero exit on failure.
- The adv-r series is mutation-driven: the r7 commit explicitly says each no-probe
  test was proven against its mutation. The review findings are the evidence, not
  a model benchmark.

## Routing doc at 11-23

`model-routing.md` here is the 11-23 version. Compared with the public repo at
`5c0514e` (2026-12-02), the public file is a superset: it adds the pixel-art,
app-round, verdict-v3 and token-saving sections. Five old lines were **replaced**,
and they are corrections, not lost measurements:

- `pro` was described as "→ Neon, host mapping unverified" — later observed as
  Hydrogen XHigh.
- `long_context` fallback was Carbon high — later lowered to Carbon medium.
- Flash-Lite appeared as an available subagent model — later removed.
- An earlier "official facts" paragraph and one long classifier paragraph were
  rewritten.

No measured number was deleted.

## Excluded

`docs/argon-field-notes.md` in this repo is the same field-notes file excluded
from the main harvest: it contains local real-case session observations. Not
copied; see root `sources.md`.

## Provenance

`git clone https://github.com/ezbitbot-boop/lazyneon-history-private.git` into
`/tmp`, no writes, no checkout of another branch. Head `b945b44`; `git log` 20
commits; `CHANGELOG.md` at head is 0.3.0 + Unreleased.