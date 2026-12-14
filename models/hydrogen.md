# Gemini 4 Hydrogen

Execution worker. Never a gate: it had the most clean false alarms and the
weakest pixel-art blind score.

## Strengths (measured)

| Area | Result | Source |
|---|---|---|
| Implementation F13 | 5/5 at 28 s, ~22.8k tokens | `benches/implementation-arms/` |
| R7 hard tasks alone | 11/13 (same as Neon) | `benches/app-r7-r9/` |
| Neon plan → Hydrogen execute | 12 graded / 13 real (best arm) | `benches/app-r7-r9/` |
| Hard OCR | CER 1.1%, 457/460 numbers, fastest | `benches/ocr-stt/` |
| Pixel art round 1 | 24/24 strict pass | `benches/pixel-art/` |
| Speed | fastest on several mechanical tasks | bench logs |

## Failure modes

- **Most clean false alarms** on 100 verdict cases: 10/33; 36% (8/22) on the v2
  retest. This is why high is never a gate.
- **Vertical text:** added digits (11→111 twice, 918396→9918396) on hard OCR.
- **Korean STT:** natural CER 2.1% high, 0.4% xhigh with 333 hallucinated words
  at 232 s/clip; the "Hydrogen is better at Korean" hypothesis was not confirmed.
- **Pixel art:** last in round 2 (56.9) and round 3 (54.4, blind 13.9%), despite
  strict-passing round 1.
- **Subagent tier confusion:** `invoke_subagent Model: "pro"` is labelled Neon but
  ran as Hydrogen XHigh in 33/33 runs. `inherit` after an Orchestrator plan also
  inherits Hydrogen.

## Routing position

`long_execution` and `parallel_workers` only. No gates, no PII/security/forensic
work, no OCR of vertical text or numbers, no pixel art.

## Caveats

Host tier mapping is unverified. Nested `agy --model` inside `/ulw` was never
tested (`unverified-nested`).