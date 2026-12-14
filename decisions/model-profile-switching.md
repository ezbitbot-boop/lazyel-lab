# Switchable model profiles — Gemini 3.8 workhorse + Claude 5.5 verdict lane

**Changed:** `model-catalog.json` gained `activeProfile` and named profiles
(`gemini38-claude55` active, `argon` pending). `apply-model-profile.mjs` renders
`<!-- MODEL-PROFILE:BEGIN <id> -->` blocks across source skills and guides;
`doctor` checks that the active profile exists, is not pending, and has no marker
drift. `npm run audit:model-profile` is wired into `npm run check`.

**Date:** 2026-10-03 (0.8.0), following the Claude 5.5 catalog update.

**Repo:** `owner-org/LAZYANTIGRAVITY` commits `a2c4bdf` (Claude 5.5 tiers,
0.7.1), `af42793` (profiles, 0.8.0), `1d856af` (fixture-isolated profile tests,
strict flags).

**Test that justified it:** model changes kept drifting between catalog, budgets,
skills and README. Tests pin the profile marker blocks and fail on drift; profile
application is fixture-isolated so a test cannot edit the real tree. The Claude
lane exists to preserve scarce Claude quota: only a single final-verdict lane
inherits on Claude sessions.

**Evidence:** `benches/lazyantigravity-release/CHANGELOG.md`;
`test/aggregate-model-catalog.test.mjs` and profile tests.

**Limit:** this is configuration correctness, not a quality comparison between
Gemini and Claude on the same task. No such paired benchmark exists here.