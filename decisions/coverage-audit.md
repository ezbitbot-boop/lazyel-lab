# Coverage audit — refuse circular self-audits

**Changed:** `scripts/coverage_audit.mjs`. Refuses to run without `--source`.
Extracts records from the source document (table rows, bullets, numbered items),
matches them into targets with a strong-key rule, and emits a receipt with
per-item source-line → target-location mapping. `--min` relaxes the required
coverage rate. Contract rule added to `AGENTS.md`; 4 node tests.

**Date:** 2026-08-30.

**Repo:** `owner-org/LAZYANTIGRAVITY` commit `31662c1`.

**Test that justified it:** the same circular "21/21 전수 일치" audit as the
stop-claim guard. The model compared its output against a keyword list it had
written itself. Requiring an external source makes that structurally impossible;
the receipt shows where each item landed.

**Evidence:** `benches/lazyantigravity-release/CHANGELOG.md`;
`test/coverage-audit.test.mjs`.

**Limit:** strong-key matching can miss paraphrases; the receipt is the point, not
a perfect matcher.