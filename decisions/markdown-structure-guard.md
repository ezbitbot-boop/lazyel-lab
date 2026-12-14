# Markdown structure guard — catch generation-time stripping

**Changed:** `scripts/markdown_structure_guard.mjs`, wired FAIL_CLOSED into the
write-family PostToolUse matcher. Detects empty link text `[](...)`, empty bullets
`-  : `, empty bold runs, unbalanced `$` math delimiters (inline code and NTFS
names like `$MFT` excluded), unclosed code fences, and table column mismatch.
Supports `--check <path…>` for CI.

**Date:** 2026-08-30.

**Repo:** `owner-org/LAZYANTIGRAVITY` commit `140adab`.

**Test that justified it:** long model outputs lost content during generation —
links, table cells and math delimiters were silently dropped, and the artifact
looked complete. The guard treats structure loss as a write failure instead of a
cosmetic issue. 14 node tests cover block/pass/degrade paths.

**Evidence:** `benches/lazyantigravity-release/CHANGELOG.md` ("Guard Pack"),
`benches/lazyantigravity-release/README.md`.

**Limit:** it checks structure, not semantic completeness. A structurally valid but
empty section passes.