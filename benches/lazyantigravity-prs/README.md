# LazyAntigravity pull requests

All 8 PRs returned by `gh pr list --state all` on 2026-12-06. Bodies are copied
verbatim in `all.md`; `index.tsv` is the machine index. Branches without a PR
(`codex/fix-lazyantigravity-release-gates`) are in
`../lazyantigravity-branches/`.

| # | State | Head | Merged | Test evidence in body |
|---:|---|---|---|---|
| 1 | merged | `feat/integrate-image-prompt-skill` | 2026-08-14 | 113 tests pass; aggregated tests made Gemini 3.7-aware |
| 5 | open | `feat/harness-adoptions-2026-10` | — | per-commit 347/0, 342/0, 15/15 components (see branch evidence) |
| 6 | merged | `fix/drop-gpt-oss-120b` | 2026-11-08 | `npm test` 340 pass / 0 fail; components 15/15; model-profile audit pass |
| 7 | merged | `fix/ci-20261108` | 2026-11-08 | static check on Node 25: "No violations in 304 files"; CI run 41746554565 |
| 8 | merged | `fix/windows-ci-20261108` | 2026-11-08 | macOS 4/4 doctor-runtime; Windows verified by the PR CI job |
| 9 | open | `feat/hypercore-ideas` | — | baseline `npm ci && build && test` exit 0 (344 + 5); after `npm run check` exit 0, node:test 350 fail 0, vitest 35, components 15/15; 6 new tests |
| 10 | open | `feat/hypercore-more` | — | node --test 350 → 358, 2 failures identical before/after; vitest 35/35; dummy corpus byte-identical |
| 11 | open | `feat/carbon` | — | no new test (data/doc change); 8/8 profile + catalog tests |

## What the PRs add as evidence

- **#6** is a catalog-hygiene change justified by the Antigravity model page
  (`gpt-oss-120b` removal date), not by a benchmark. Its test record is the whole
  suite count at that commit.
- **#7/#8** are CI fixes: the failing assertion is the evidence (Node 20 flag,
  Windows CRLF, `.cmd` spawn, EINVAL). No model was involved.
- **#9/#10** are the only PRs with new behaviour tests: evidence-binding stale
  detection (6 tests) and UI-slop detection (7 tests, 42 rules, always exit 0).
- **#11** explicitly says no test was added; the existing profile/catalog tests
  pass.

## Limits

- Bodies are author statements; nothing was rerun. Open PRs may have drifted from
  their branch heads.
- PR #5's body is long and cut in some views; `all.md` has the API copy.
- Windows CI results are referenced by run ID, not reproduced here.

## Provenance

`gh pr list -R owner-org/LAZYANTIGRAVITY --state all --limit 100 --json
number,title,state,headRefName,baseRefName,mergedAt,createdAt,url,body` on
2026-12-06. Repository HEAD `98e0a25`.