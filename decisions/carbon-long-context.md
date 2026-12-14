# Long-context fallback — Carbon medium, not high

**Changed:** Neon in-Antigravity context is 512K; the 1,048,576 unified limit stays
API-only. The `long_context` fallback moved from Carbon high to Carbon medium. The
600 s cap stays (Carbon p95 526 s). Flash-Lite was removed from the emergency
fallback because it is not in the Antigravity model table; an exhausted quota
means checkpoint and stop, not switch models.

**Date:** 2026-11-26.

**Repo:** LazyNeon `aa0abb4` (follows `antigravity.google/docs/models`), with the
rate evidence in `benches/app-r7-r9/model-routing.md`.

**Test that justified it:** AA-Omniscience hallucination rate, secondary summary:
Carbon medium 4.2%, Carbon high 11.4%. Latency cap from the 100-case run: p50
212 s, p90 492 s, p95 526 s. The 250k threshold is an unmeasured assumption.

**Evidence:** `benches/verdict-120/README.md` (100-case latency/accuracy);
`benches/app-r7-r9/model-routing.md` (limits).

**Limit:** the hallucination numbers are a secondary source at anecdote level, not
our measurement. No case near 250k tokens was tested.