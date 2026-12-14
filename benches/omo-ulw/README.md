# Harness overhead — plain omp vs ulw vs omo vs dori (2026-11-27)

Not a model-quality test. It measures what the orchestration layer costs on an
identical task, to decide whether `ulw`/omo-style stacks pay for themselves in
tokens, time and memory.

## Setup

- Same model (`claude-sonnet-5-5`), same prompt, fresh git repo and throwaway
  `HOME` per run.
- Task: implement three duration functions until `python3 -m unittest -v` passes
  (10 tests, 33 subtests).
- One warm-up per config, then 5 interleaved rounds: plain → ulw → omo → dori.
- Raw artifacts were under `tmp/bench-omo/` (not copied).

## Results (median of 5)

| Metric | plain omp | omp + ulw | omo | dori |
|---|---:|---:|---:|---:|
| Tests pass | 5/5 | 5/5 | 5/5 | 5/5 |
| Total tokens / run | 57,047 | **44,346** | 85,637 | 86,671 |
| First-request context | **11,491** | 12,617 | 25,465 | 25,770 |
| Time to answer, s | 12.97 | **11.41** | 14.40 | 15.57 |
| Wall time, s | 12.99 | **11.43** | 17.14 | 18.00 |
| Startup → first request, s | **0.28** | 0.30 | 0.58 | 0.55 |
| Peak RSS, process tree, MB | **368** | 371 | 1,264 | 1,219 |
| Processes at peak | 1 | 1 | 6–9 | 6–7 |
| API cost, USD | 0.039 | **0.032** | 0.065 | 0.067 |

## Findings

- ulw adds +1,126 context tokens but its runs used fewer turns, so total tokens
  came out lower. Treat ulw ≈ plain on tokens; the gap is turn-count noise.
- omo/dori are 1.5–1.9× tokens, mostly a 25.5k per-request context re-sent every
  turn, and ~3.4× RSS (two `claude` CLI processes, a second runtime bundle,
  codemode kernels, ast-grep-mcp).
- In 4 of 10 senpi runs the process hung 27–31 s after the answer: the
  `session_shutdown` handler overran and memory reflection failed.
- Dori skill overhead is +305 tokens when not invoked; invoking it adds ~3.3k
  tokens (bytes/4, inference) plus references.

## Files

`omo-ulw-bench-20261127.md` — full method, exact commands, versions, configs.

## Limits

One task family, 5 runs, one model. Success is identical across configs, so the
result is cost only.