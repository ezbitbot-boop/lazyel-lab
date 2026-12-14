# Claim-evidence guard — capability claims need execution evidence

**Changed:** `awt-guard` (2026-09-27) and the claim-evidence contract. A skill
claiming it ran something (verified, fail-closed, tested) must show execution
evidence; `verified`-class language is reserved for runs with verifier output.

**Date:** 2026-09-27.

**Repo:** `owner-org/LAZYANTIGRAVITY` commits `bcc0c64` (awt-guard) and
`e6af0fb` (claim-evidence enforcement + skills-tree audit).

**Test that justified it:** the field record shows unearned certainty: "tests pass"
without a test run, "verified" without a method, baseless absolute guarantees, and
tool support claimed without a run. The guard makes the words match the evidence
class.

**Evidence:** `benches/lazyantigravity-release/CHANGELOG.md` (0.7.x era);
`decisions/stop-claim-guard.md` (same failure family).

**Limit:** it enforces evidence presence and class, not correctness of the
evidence. A real command run with the wrong scope still passes.