# LazyAntigravity full history — docs and bench files

`git log --all -p` over `docs/`, the four `scripts/bench-*.mjs` files and
`components/rules/scripts/bench-codex-rules.mjs`. The patch (128 KB, 7 commits)
is copied verbatim as `history-docs-bench.patch`.

## What the history contains

| Commit | Date | Evidence |
|---|---|---|
| `a042fb6` | 2026-06-12 | initial commit; bench scripts/or docs first appear |
| `1781152` | 2026-08-29 | 0.7.0 release: assurance and docs hardening |
| `db8224e` | 2026-08-30 | ledger append made O(1) with a per-run state cache |
| `0c8b759` | 2026-08-28 | MCP workspace confinement; security tests made real |
| `1c5bf11` | 2026-08-31 | Insane-Search v2 spec (research-mcp, claim-ledger gate) |
| `e2a22f0` | 2026-09-18 | hook aggregation + hardening contract tests |
| `7558ca9` | 2026-09-24 | `bench-hook-paths --update-readme` writes measured results into README |

Only two commits touch `docs/`; most measurement evidence lives in
`README.md`, `CHANGELOG.md` and bench scripts, not in a docs tree. That is why the
patch is small.

## Measured hook-path benchmark

Copied to `hook-benchmark.md`. Measured 2026-09-24, Node v24.19.0 (win32),
baseline `e7a294d`, µs/call batch means:

| Hook path | p50 current | p95 current | p50 baseline |
|---|---:|---:|---:|
| `payloadNormalization` | 2.3 | 6.5 | 2.3 |
| `shellPermissionPolicy` | 0.6 | 1.6 | 0.6 |
| `workingMemoryFormatting` | 0.5 | 1.3 | 0.5 |
| `evidenceContractValidation` | 2.6 | 4.3 | 2.5 |

Scope, in the file itself: warm in-process synthetic function comparison,
alternating batch order; includes loop/timer overhead; no host, cold startup,
network, daemon, filesystem or subprocess latency; not an improvement claim.

## Other bench scripts in the history

- `bench-ast-index.mjs` — ast-index lookup benchmark.
- `bench-daemon-rtt.mjs` — daemon round-trip; starts a sandbox daemon.
- `bench-hook-paths.mjs` — the table above; `--update-readme` splices it into the
  README marker block.
- `bench-ledger-append.mjs` — ledger append; ROADMAP records 9.85/8.98/8.84/8.56 ms
  at 100/400/800/1200 events after the O(1) fix.

## Limits

- `git log --all -p` was limited to the named paths. Source/test diffs across
  branches are not copied; branch evidence is in `../lazyantigravity-branches/`.
- The 2026-09-24 numbers are one machine (win32) and one Node version.

## Provenance

Local clone HEAD `98e0a25`; `git log --all` covers every remote branch and tag.
The patch keeps commit headers in `COMMIT <sha> <date> <subject>` form.