# Neon gates + Hydrogen workers

**Changed:** LazyNeon 0.2.0/0.3.0 made Neon the orchestrator and gate model, with
Hydrogen as execution worker. Argon was removed from routing at the owner's
request; historical Argon measurements were kept as provenance only. Gate
enforcement moved into code (`classify-task.mjs`, routing JSON), not prose.

**Date:** 2026-11-19/20.

**Repo:** LazyNeon `9df8a1a` (0.3 release; 0.2.0 changes are in the same
changelog lineage).

**Test that justified it:** the LazyArgon measurements showed verdict accuracy was
model-sensitive and that Hydrogen produced the most clean false alarms; the
architecture therefore separates "who decides" (Neon) from "who executes"
(Hydrogen). Offline verification: 373 core tests pass; workspace 1,511 Python
tests pass, 0 fail; node 6.

**Evidence:** `timeline/lazyneon-gemini4-neon.md`;
`benches/app-r7-r9/model-routing.md` (Neon plan → Hydrogen execute 13/13 vs 11/13
for either alone).

**Limit:** Neon gate tiers are `[미측정]` on the host. The 13/13 is an app run,
not an Antigravity `/ulw` measurement.