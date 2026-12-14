# LazyArgon — Gemini 4 Argon (2026-10-09 → 2026-11-20)

Repositories: LazyArgon core + `lazyargon-workspace` (workspace HEAD `7a534ed`
in the local copy), assets in `shared/lazyargon-assets`.

Argon was the first Gemini 4 model the Lazy line actually measured. This era
produced the verdict, forensic, OCR/STT and implementation numbers that LazyNeon
inherited as "historical evidence".

## Chronology

| Date | Test / event | Result | Where |
|---|---|---|---|
| 2026-10-09 → 11-03 | field use of Argon on the Antigravity host and CLI | 60 s no-response cutoff; compaction without re-read introduced 6 invented identifiers; rules file >token budget dropped whole (118,908 B → 0 injected, 24,024 B → all injected) | `sources.md` (field notes excluded) |
| 2026-11-13 | 100-case verdict comparison (13 families) | Argon high 72/100, Hydrogen high 65, Carbon high 62 (14 print timeouts) | `benches/verdict-120/` |
| 2026-11-13 | implementation arms, 5 F13 cases × 8 configurations | every arm 5/5; single-session Argon high cheapest | `benches/implementation-arms/` |
| 2026-11-14 | forensic-bench, 10 tasks | Argon 55/62 facts, Carbon 60/62 valid facts; Task 10 invalid | `benches/forensic-bench/` |
| 2026-11-15 | 41 hard verdict cases, Argon medium vs high, Carbon medium | Argon medium = high 22/41 (same solved set), 14.3 s vs 42.1 s, 52k vs 207k output tokens; Carbon medium 20/41 | `benches/verdict-120/` |
| 2026-11-15 | Carbon vs Argon web survey + effort table | third-party and anecdotal sources, labelled by source class | `sources.md` |
| 2026-11-16 | STT: 20 synthetic clips, 5 models | natural-voice CER: 3.8 Flash 0.0%, Argon high 0.1%, Argon medium 0.3%, Hydrogen high 2.1% | `benches/ocr-stt/` |
| 2026-11-16 | STT: 13 real clips (Zeroth-Korean, CC BY 4.0) | raw CER 3.8 Flash 0.3%, Argon high 13.0%; digit-normalized both 0.0%; local faster-whisper 1.2% normalized | `benches/ocr-stt/` |
| 2026-11-20 | LazyNeon 0.2 | Argon removed from routing; measurements kept as provenance only | `decisions/neon-gate-routing.md` |

## Measured numbers that drove decisions

| Measurement | Value | Decision it justified |
|---|---|---|
| Argon medium vs high, 41 hard cases | equal pass rate, 3× faster, 4× fewer output tokens | default/verdict role = Argon medium (`decisions/…` lapsed when Neon replaced Argon) |
| Argon high vs Carbon high, 100 cases | 72 vs 62 exact; Carbon 14 timeouts, p95 526 s | Carbon not used as a gate/planner |
| Carbon high latency | p50 212 s, p90 492 s, p95 526 s | long-context cap 600 s |
| Carbon hallucination rate (secondary AA-Omniscience) | medium 4.2%, high 11.4% | long-context fallback lowered to Carbon medium |
| OCR 30 / hard OCR 40 | Argon/Neon/Carbon CER 0.0%; Hydrogen 1.1% with digit additions | OCR stays tool-first; Hydrogen excluded from vertical text |
| Korean STT | Flash High and Argon High tie at the ceiling on real speech | `gemini-3.8-flash-high` retained for STT history; local whisper kept beside it |
| Rules-file budget cliff | 118,908 B injected 0; 24,024 B injected fully | rules split to ≤10 KB `AGENTS.md` + separate keyword table |

## What the tests fixed in the product

- **Stop-claim guard.** A self-audit that claimed "100% 전수 일치" was circular
  (audited against its own keyword list). `stop_claim_guard.mjs` blocks completion
  claims without commands run, test counts, artifact paths or a commit SHA.
- **Coverage audit.** `coverage_audit.mjs` refuses to run without `--source`, so a
  circular audit is structurally impossible.
- **Markdown structure guard.** Detects generation-time stripping: empty links,
  empty bullets, unbalanced `$`, unclosed fences, table column mismatch.
- **Write chunking.** Large single `write_to_file` calls (10 KB+, ~1,200 lines)
  triggered 60 s cutoff loops; the rule is ≤100 lines / ~20 KB per write.
- **Post-compaction re-read.** Edits after compaction without re-reading produced
  invented identifiers; the rule requires re-reading before editing.
- **Rules budget.** Observed cliff, then a hard budget in `doctor.mjs`.

## Limits

- The field notes mix public reports with local real-case sessions. The local
  sessions are excluded from this archive (see `sources.md`).
- 41-case set is biased toward cases other models got wrong; n=41 cannot resolve a
  2-case gap.
- The forensic bench's Task 10 is invalid (the clean image sat in the run
  directory); only the 62-fact valid figures are used. The original `results.md`
  mixed in 71 Carbon facts.

## Sources

- `benches/verdict-120/`, `benches/implementation-arms/`, `benches/forensic-bench/`,
  `benches/ocr-stt/`
- `shared/carbon-*.md`, `shared/lazyargon-assets/README.md` (summarised; see
  `sources.md`)