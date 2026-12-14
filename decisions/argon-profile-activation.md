# Gemini 4 Argon profile activation

**Changed:** the `argon` profile moved from pending to active; redundant skills
and hooks were pruned in the same change. Session defaults and subagent lanes
followed the profile renderer.

**Date:** 2026-10-14.

**Repo:** `owner-org/LAZYANTIGRAVITY` commit `27387d9`.

**Test that justified it:** `doctor` profile checks and the catalog/profile tests
(the profile cannot activate with drift or a missing id). There is **no
benchmark** that justified this timing; activation preceded the measured Argon
bench era (2026-11-13 onward). State that rather than imply a score.

**Evidence:** `benches/lazyantigravity-release/CHANGELOG.md`.

**Limit:** activation is a routing/configuration decision. The quality evidence
for Argon arrived later (`models/argon.md`) and Argon was removed from the
LazyNeon routing on 2026-11-20.