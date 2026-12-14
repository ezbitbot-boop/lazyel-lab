# Rules token budget — ≤10 KB `AGENTS.md`

**Changed:** rules were split into a ≤10 KB `AGENTS.md` plus a separate keyword
table (`docs/keyword-routing.md`); `doctor.mjs` gained `rules.budget` and a combined
SessionStart-context limit. LazyNeon later enforced 16,000 B / 24,000 B budgets and
counted injected text, not just file bytes.

**Date:** observed 2026-10/11; enforced 2026-11-20 (LazyNeon `3e3e3b0`) and
2026-11-26.

**Test that justified it:** on the Argon host a rules file above the budget was
**dropped whole**, not truncated. Measured cliff: 118,908 B `AGENTS.md` → 0
injected; 24,024 B → all injected. A 21.9 KB rules file was therefore unsafe.

**Evidence:** `timeline/lazyargon-gemini4-argon.md`; source field notes excluded
from this archive for real-case content (see `sources.md`). LazyNeon
`CHANGELOG.md` 0.4.1/0.4.4.

**Limit:** the exact host ceiling varies by version and was not re-measured; the
budget is conservative.