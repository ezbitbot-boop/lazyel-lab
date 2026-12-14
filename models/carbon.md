# Gemini 4 Carbon

## Strengths (measured)

| Area | Result | Source |
|---|---|---|
| Adversarial review, 8 docs | 4/4 defects fixed, 4/4 correct docs kept | `benches/app-r7-r9/` |
| R7 hard tasks, batches 2–4 | 13/13, ~20 min per batch | `benches/app-r7-r9/` |
| Hard OCR, 40 images | CER 0.0%, 460/460 numbers, 0 invented lines — only at 10 images/batch | `benches/ocr-stt/` |
| Pixel game kit | 99.5 (round 2), 88.4 (round 3) — best of all arms | `benches/pixel-art/` |
| Pixel two-stage fixer | Redrew all 6 Neon drafts; route 82.5 vs 74.0 Neon | `benches/pixel-art/` |
| Verdict B60 | 52/60, best baseline | `benches/verdict-b60/` |
| Forensic bench | 60/62 facts, 5/6 on obfuscated PowerShell | `benches/forensic-bench/` |
| Implementation arms | 3/3 swarm cases | `benches/implementation-arms/` |

## Failure modes

- **Latency:** p50 212 s, p90 492 s, p95 526 s on the 100-case verdict set;
  14/100 hit the 10-minute print cap (10 concentrated in image cases).
- **Silent batch failure:** 5- and 13-task batches ended with no output; only
  2–4 tasks (or 10 OCR images) are stable.
- **Hallucination at high:** 11.4% vs 4.2% at medium (AA-Omniscience, secondary
  source) — the reason the long-context fallback is Carbon medium.
- **Weak areas:** photo conversion and walk animation in pixel art; 0% blind on
  photo conversion in round 3.
- **Over-severity:** same `flag → fail` problem as Neon in verdict rounds.
- **No subagent tier reaches Carbon**, so a Carbon step is a separate session the
  user opens.
- Price doubled on 2026-12-01 (API), noted in routing copy.

## Routing position

Long-context fallback (medium), pixel-art kit (medium), two-stage fixer in a
separate session, OCR alternative at 10 images/batch. Not a gate, not a planner.

## Caveats

Verdict accuracy when answered was comparable to Argon (72.1% vs 72.7%), but the
latency made it impractical. Only Carbon high was measured for the 100-case set;
medium was measured on verdicts and long-context notes.