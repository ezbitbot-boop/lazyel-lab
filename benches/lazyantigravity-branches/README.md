# LazyAntigravity remote branches (2026-06 → 2026-11)

Branches that never landed on `main`. Harvested from
`owner-org/LAZYANTIGRAVITY` after `git fetch --all --tags`.

`branches.tsv` is the machine list. `commit-evidence.txt` holds the full commit
messages (including every `Tested:` / `Not-tested:` line). `feat-carbon.diff` and
`release-gate-self-contained.md` are the two small branch artefacts worth reading
without the source tree.

| Branch | Head | Date | Ahead / behind main | PR | Test evidence |
|---|---|---|---:|---|---|
| `codex/fix-lazyantigravity-release-gates` | `904edbf` | 2026-06-27 | 2 / 330 | none | `npm test`, `npm run build`, lsp test+check, ulw-loop test, `npm audit --omit=dev`, `npm pack --dry-run`, clean-copy packed consumer smoke. Not tested: live Antigravity GUI, native Windows Git Bash. |
| `feat/carbon` | `ad4cc6c` | 2026-11-11 | 1 / 0 | #11 open | No new test; `model-profile.test.mjs` + `aggregate-model-catalog.test.mjs` 8/8 including `--check`. |
| `feat/harness-adoptions-2026-10` | `f751b5d` | 2026-10-21 | 10 / 7 | #5 open | Per-commit: 347 pass / 0 fail + 15/15 components; 342/0 + 15/15; 342/0; 9 + 2 component tests. |
| `feat/hypercore-ideas` | `1dbc429` | 2026-11-10 | 1 / 0 | #9 open | Baseline 344 + 5; after `npm run check` exit 0, node:test 350 fail 0, vitest 35, components 15/15; 6 new evidence-binding tests. |
| `feat/hypercore-more` | `0e483e9` | 2026-11-10 | 7 / 0 | #10 open | node --test 350 → 358, 2 failures identical before/after; vitest 35/35; doctor unchanged; no skills drift; dummy corpus byte-identical. |
| `feat/integrate-image-prompt-skill` | `a8556a4` | 2026-08-22 | 3 / 247 | #1 merged 2026-08-14 | "113 tests pass"; aggregated tests made Antigravity/Gemini-aware; hook/MCP/catalog pass. |

## What each branch adds

- **release-gates (June):** makes the plugin self-contained: bundles the LSP
  runtime, git-bash CLI, package-smoke fixtures and skill surfaces so a clean clone
  and a packed consumer work without sibling checkouts. The commit body is the
  strongest test record: clean-copy packed consumer smoke, pack dry-run, audit.
  The branch is 330 commits behind current `main`, so the diff against `main` is
  not a change set; read the two commits instead.
- **carbon (Nov):** adds Carbon low/medium/high to `availableModels` and the README
  model table. 26 added lines, no removals. Open PR #11.
- **harness-adoptions (Oct):** plan Test-decision honouring, owner-decision gates,
  blocked `- [~]` retry budget, git-hook-bypass denial, credential blocking in
  memory, transcribe.cpp local STT, progress-based plan review. 10 commits.
- **hypercore-ideas / -more (Nov):** handoff skill, fingerprint-bound evidence
  (`--fingerprint` / `--check-ledger`), honest verifier labels, stage artifact
  paths, failure_class convention, UI-slop detector (42 rules, always exit 0,
  7 tests), image-prompt pre-checks. PR #10 stacks on #9.
- **integrate-image-prompt (Aug):** the v0.3.2 Antigravity-first + Gemini 3.7
  branch that became PR #1.

## Limits

- "Ahead / behind" uses `origin/main..branch`; a merged-but-old branch (PR #1,
  release gates) shows many behind commits, not unmerged work.
- Test counts are the author's reported numbers from commit/PR bodies. They were
  not rerun here; the sources are read-only and the branches are old.
- No branch was checked out; only `git log` and `git diff` were read.

## Provenance

Repository HEAD at harvest: `98e0a25` (2026-11-08). Branch heads as in
`branches.tsv`. Remote: `https://github.com/owner-org/LAZYANTIGRAVITY`.