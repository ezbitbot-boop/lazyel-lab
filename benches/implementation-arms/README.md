# Implementation arms — F13 orch-pilot (2026-11-13)

Five code-fix cases: edit a Python file until hidden tests pass. Eight execution
configurations, run sequentially with `agy` 1.5.6.

## Results

| Arm | n | Pass | Median s | Tokens/case | Weekly pts |
|---|---:|---:|---:|---:|---:|
| plain Argon high | 5 | 5 | 32 | 17.5k | 0.01 |
| plain Hydrogen high | 5 | 5 | 28 | 22.8k | ~0 |
| subagents (Argon high) | 5 | 5 | 131 | 33.3k | 0.32 |
| built-in Orchestrator | 5 | 5 | 110 | 47.0k | 0.35 |
| lazyorch (plan/work/review) | 5 | 5 | 202 | 78.8k | 0.28 |
| lazy (3-stage `/ulw`) | 5 | 5 | 182 | 109.2k | 0.35 |
| swarm (Carbon coordinator) | 3 | 3 | 247 | ~87k | 0.80 |
| boost | 2 | 2 | ~100 | ~27.5k | n/a |

## What it decided

Every arm passed every case. F13 is at ceiling, so it separates **cost**, not
quality. The default stayed single-session Argon high (cheapest); orchestration
modes were not rejected on quality, only noted as unmeasured on large multi-file
work.

The limit is explicit in the source document: at least 10 harder multi-file cases
with Carbon-only and Argon-only arms, timeouts counted as failures, are needed
before adopting or rejecting an orchestration mode on quality.

## Files

No raw run files were copied. The table is from
`benches/app-r7-r9/model-routing.md` ("Implementation arms (orch-pilot,
2026-11-13)"). Case corpus and graders lived in `~/.dori/orch-pilot/`.

## Limits

n=5 (3 for swarm, 2 for boost), easy single-file fixes, quota readings noisy at
this size.