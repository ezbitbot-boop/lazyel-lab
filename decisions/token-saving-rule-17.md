# Token-saving rule 17 — behaviour only, no numbers

**Changed:** a row of Gemini 4 token-cutting practices was added to the rules:
pass the previous interaction ID, keep the static prefix first, choose a low
thinking level for easy work, give workers paths instead of whole files, pick the
right image resolution, slice PDFs/tables by range, and put dynamic state last.
The rule explicitly does **not** adopt the infographic's savings percentages.

**Date:** 2026-12-02.

**Repo:** LazyNeon `6420c46`, aligned with routing/handoff in `6da474e`.

**Test that justified it:** none in this repository. The source is a secondary
summary of Google AI Studio / Antigravity docs (X post 2026-11-30); its example
savings are the author's own session, not a measurement. The rule therefore carries
behaviour only, and the page says `[미측정]`.

**Evidence:** `benches/app-r7-r9/model-routing.md` ("토큰 절감 수칙",
2026-12-02), `timeline/lazyneon-gemini4-neon.md`.

**Limit:** unmeasured on the host. Do not cite savings numbers from this rule.