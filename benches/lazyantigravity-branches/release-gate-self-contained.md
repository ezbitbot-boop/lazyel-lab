198f65f 2026-06-27 07:32:31 +0900 fix: make LAZYANTIGRAVITY release gate self-contained

fix: make LAZYANTIGRAVITY release gate self-contained

Bundle runtime and skill surfaces required for clean clone, packed consumer, and Antigravity usage contracts so the plugin no longer depends on sibling checkout state.

Constraint: Deliverable must work from this repository/package boundary, including clean-copy install, pack dry-run, and installed tarball smoke.

Rejected: Rely on external lsp-tools-mcp/shared-skills sibling paths | clean clone and packed consumer validation require checked-in package-local runtimes.

Confidence: high

Scope-risk: broad

Directive: Keep generated skills and bundled runtimes synced through scripts before changing package or MCP surfaces.

Tested: npm test; npm run build; npm --prefix components/lsp test; npm --prefix components/lsp run check; npm --prefix components/ulw-loop test; npm audit --omit=dev --json; npm pack --dry-run; clean-copy packed consumer smoke.

Not-tested: live Google Antigravity GUI; native Windows Git Bash execution.

904edbf 2026-06-27 07:42:25 +0900 merge: keep release-gate branch current with upstream skills

merge: keep release-gate branch current with upstream skills

Integrate origin/main before pushing so browse, clone, sync-rules, skill-gen, ulw-research, Findings Gate, and designpowers updates stay present while the package-boundary release fixes remain testable.

Constraint: Branch must not appear to delete files added on origin/main.

Rejected: Push without integrating origin/main | that would make the branch remove upstream-added skills and tests.

Confidence: high

Scope-risk: broad

Directive: Keep shared-skills, skill-aliases, and generated skills synchronized through scripts before future package-boundary changes.

Tested: npm test; npm run build; npm --prefix components/lsp test; npm --prefix components/lsp run check; npm --prefix components/ulw-loop test; npm audit --omit=dev --json; npm pack --dry-run --json with required-file assertion.

Not-tested: live Google Antigravity GUI; native Windows Git Bash execution.

