# Lookup guard and number laundering

**Changed:** `lookup_guard.mjs` distinguishes "could not check" from "nothing
there"; `stop_claim_guard.mjs` compares claims only inside the same user-request
window and excludes line numbers, SHA fragments and the model's own earlier
messages from numeric evidence. `selfcheck_stats.mjs` measures correction rate by
kind (`corrected / (corrected + passed)`).

**Date:** 2026-11-01 → 2026-11-03.

**Repo:** `lazyargon-workspace` `637223d` (2026-11-01, initial honesty
self-check), with the 11-02/03 hardening in the same workspace (commit not
recorded here).

**Test that justified it:** observed failure shapes — a failed `Read`/`Grep`/Bash
turned into "does not exist"; a missing file expanded into "the feature is
unsupported"; a line number or hash fragment counted as a record count; `wc -l`
reported as the number of cases. These were reproduced in local sessions; the raw
session content is not copied (real case material).

**Evidence:** `timeline/lazyargon-gemini4-argon.md` (public-source summary);
`decisions/stop-claim-guard.md`.

**Limit:** the correction-rate metric depends on the guard firing; it is not an
independent accuracy measure.