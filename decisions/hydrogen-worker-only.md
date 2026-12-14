# Hydrogen is a worker, never a gate

**Changed:** Hydrogen is used only for `long_execution` and `parallel_workers`.
PII, security, forensic, evidence and verdict roles never route to it. LazyNeon
0.4.0 also excluded Hydrogen from protected work entirely.

**Date:** 2026-11-20 (routing), 2026-11-26 (family-wide exclusion).

**Repo:** LazyNeon `f46e345` (0.4.0), `00bc097` (no subagent reaches Neon).

**Test that justified it:** on the 100-case verdict set Hydrogen had the most clean
false alarms (10/33); on the v2 retest 36% (8/22). On hard OCR it added digits on
vertical text (1.1% CER, 3 real misreads). Its pixel-art blind score was last
(54.4, 13.9%). Its strength is speed and 5/5 implementation, which is exactly the
worker role.

**Evidence:** `benches/verdict-120/`, `benches/ocr-stt/`, `benches/pixel-art/`,
`benches/app-r7-r9/`.

**Limit:** false-alarm denominators differ between rounds (33 clean vs 22 clean);
the direction is consistent, the exact rate is not stable.