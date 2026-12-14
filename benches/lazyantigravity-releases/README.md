# LazyAntigravity tags and GitHub releases

11 tags exist; 10 have GitHub releases. Tag `v0.4.0` has **no release**: `gh
release view` returns 404 and the release list omits it. Its tag points at
`9d6c3fe`, dated 2026-06-10 — older than `v0.1.0` (2026-07-05), so the tag is
misplaced or from a pre-baseline history. Recorded as an anomaly, not guessed.

The 10 release notes are copied verbatim in this directory.

| Tag | Tag commit | Tag date | Test evidence in release |
|---|---|---|---|
| `v0.1.0` | `c292c0c` | 2026-07-05 | OSS baseline; no test count |
| `v0.3.2` | `b7cd79c` | 2026-08-14 | 3.7 Flash default; no test count |
| `v0.3.3` | `9ac5ef0` | 2026-08-14 | verify = `npm test`, `doctor --json` |
| `v0.3.4` | `22b1f7e` | 2026-08-14 | `node --test test/*.test.mjs` → 124 pass / 0 fail / 3 skipped |
| `v0.3.5` | `beeabf1` | 2026-08-14 | 124 / 0 / 3 skipped |
| `v0.3.6` | `ea6086e` | 2026-08-14 | 124 / 0 / 3 skipped |
| `v0.3.7` | `da1ba3c` | 2026-08-14 | 124 / 0 / 3 skipped |
| `v0.3.8` | `7b02cef` | 2026-08-14 | `node --test test` → 126 / 0 / 3 skipped |
| `v0.3.9` | `31c759d` | 2026-08-14 | test plan checked: root tests + regression that AG skills do not teach `model_tier=` |
| `v0.4.0` | `9d6c3fe` | 2026-06-10 | **no release** |
| `v0.7.0` | `5c4c020` | 2026-09-17 | 328 unit tests, 35 vitest suites, 15 component suites passing |

## What the release line shows

- The 0.3.4–0.3.8 run is a flat 124-test plateau during the Antigravity/Gemini 3.7
  migration; 0.3.8 adds two tests.
- 0.7.0 is the first release that states component and vitest counts together
  (328 / 35 / 15), matching the era's `npm run check`.
- Release notes are the only place some counts survive; `CHANGELOG.md` does not
  carry them.

## Provenance

`gh release view -R owner-org/LAZYANTIGRAVITY <tag>` on 2026-12-06, account
`ezbitbot-boop`. Release notes copied verbatim; tag→commit and dates from the
local clone at `98e0a25`.