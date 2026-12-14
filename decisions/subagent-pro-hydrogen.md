# Subagent tier `pro` is Hydrogen, not Neon

**Changed:** `subagent_tiers.pro` now records Hydrogen. `invoke_subagent Model:
"pro"` is labelled Neon but was observed running as `gemini-4-hydrogen-tiered-xhigh`
in 33/33 runs; `inherit` subagents after an Orchestrator plan inherit Hydrogen.
Neon-only gates in a non-Neon session refuse with "switch the model picker to
Gemini 4 Neon" instead of delegating. Protected material (PII/security/forensic/
evidence) gets `delegation: "forbidden"`.

**Date:** 2026-11-26.

**Repo:** LazyNeon `00bc097`.

**Test that justified it:** 33 observed subagent runs, all Hydrogen XHigh. The
`pro` label was misleading; two upstream issue reports (#1824, #1710) describe the
same behaviour, with no Google confirmation.

**Evidence:** `benches/app-r7-r9/model-routing.md` ("Verified paths inside a /ulw
session").

**Limit:** host tier mapping is still unverified; nested `agy --model` inside
`/ulw` was never tested (`unverified-nested`).