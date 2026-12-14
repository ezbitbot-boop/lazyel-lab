# Gemini 4 Argon

Released 2026-09-30 (limited), GA 2026-10-13, removed from Antigravity on
2026-11-30. LazyNeon removed it from routing on 2026-11-20.

## Strengths (measured)

| Area | Result | Source |
|---|---|---|
| 100-case verdict | 72/100 exact, 38 s median | `benches/verdict-120/` |
| 41 hard verdict cases | medium = high 22/41; 14.3 s vs 42.1 s; 52k vs 207k output tokens | `benches/verdict-120/` |
| Forensic bench | 55/62 facts, fastest (77 s median) | `benches/forensic-bench/` |
| Implementation | 5/5 at 32 s, ~17.5k tokens, ~0.01 weekly points | `benches/implementation-arms/` |
| OCR | CER 0.0%, 100% numbers | `benches/ocr-stt/` |
| Korean STT | natural CER 0.1%, real-speech normalized CER 0.0% | `benches/ocr-stt/` |
| Korean long-form writing | best-in-class per field notes (public reports) | `timeline/lazyargon-gemini4-argon.md` |

## Failure modes

- **Safety filter:** refused the obfuscated-PowerShell task (0/6 facts).
- **Host cutoffs:** large writes (10 KB+, ~1,200 lines) and long thinking hit a
  60 s no-response cutoff; "Model unavailable, retrying (k/9)" loops.
- **Compaction drift:** after two auto-compactions it edited without re-reading
  and introduced 6 nonexistent identifiers.
- **Token burn:** ~24k output/thinking tokens per run; low→high 6× time, 13× cost.
- **Self-reported numbers** disagree with the artifact (167 vs 163 characters).
- **Scope literalism:** implements only what was asked; ambiguous prompts produce
  duplicate functions.
- **Removed:** no longer available in Antigravity after 2026-11-30; keeping it in
  a fallback chain would point at a missing model.

## What it left behind

The verdict, forensic, implementation and STT numbers are the historical baseline
LazyNeon inherited. The routing itself no longer uses Argon.

## Caveats

The 41-case set is biased toward hard misses. Public field observations are not
reproduced measurements.