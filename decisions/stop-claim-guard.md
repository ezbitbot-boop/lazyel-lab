# Stop-claim guard — block completion claims without evidence

**Changed:** `scripts/stop_claim_guard.mjs` (Stop + SubagentStop). A final message
claiming completion (완료/전수/100%/무결점/모두 통과…) without falsifiable evidence
(commands run, test counts, artifact paths, commit SHA) gets
`{"decision":"block"}` with the evidence checklist. Honors `stop_hook_active`,
degrades to a no-op on unparseable payloads, never exits non-zero.

**Date:** 2026-08-30 (guard pack v1.0.0).

**Repo:** `owner-org/LAZYANTIGRAVITY` commit `140adab`; later honesty
extension in `lazyargon-workspace` `637223d` (2026-11-01).

**Test that justified it:** a deepfake-forensic-radar self-audit claimed "100%
전수 일치" while auditing against its own keyword list — a circular audit. Field
observations added the other failure shapes: "tests pass" declared without a test
run, self-reported numbers that disagree with the artifact (167 vs 163 characters),
and failed lookups reported as "nothing there".

**Evidence:** `benches/lazyantigravity-release/README.md` (guard pack table);
`timeline/lazyargon-gemini4-argon.md` (failure modes); 14 node tests covering
block/pass/short-circuit/payload-degrade.

**Limit:** the guard checks the presence of falsifiable evidence, not that the
evidence is true. Execution binding is still self-reported (open item 9 in
`ROADMAP.md`).