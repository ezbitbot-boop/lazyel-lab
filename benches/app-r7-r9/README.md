# Gemini app rounds R7–R9 (2026-11-27 → 11-29)

Hard-task, OCR, report and adversarial-review runs in the Gemini desktop app
(Task mode, default thinking level, Ultra account). They are evidence for rule
text and app behaviour, **not** for Antigravity `/ulw` tiers.

## Environment

- Gemini desktop app, Task mode, connected folder only; no shell.
- One run per case; synthetic corpora.
- Two graders were corrected during the rounds (document identifiers, F12).

## R7 — hard tasks, 13 cases

LazyArgon orch-pilot hard cases: 3 document, 5 implementation, 3 research,
2 review. Hidden graders.

| Arm | Doc /3 | Impl /5 | Research /3 | Review /2 | Pass /13 | Notes |
|---|---:|---:|---:|---:|---:|---|
| Neon alone | 1 | 5 | 3 | 2 | 11 | one wrong document name, one grader pattern miss |
| Hydrogen alone | 3 | 5 | 1 | 2 | 11 | evidence line numbers off in two research cases |
| Neon plan → Hydrogen execute | 2 | 5 | 3 | 2 | 12 graded, 13 real | one doc fail is a grader false positive |
| + Neon review stage | 2 | 5 | 3 | 2 | same | review found no problem on all 13, 0 edits, ~2.5 h |
| Carbon alone, batches 2–4 | 3 | 5 | 3 | 2 | 13 | ~20 min/batch; 5- and 13-case batches produced no output |

**Decision:** splitting planning from execution is the gain (11 → 13). The added
review stage changed nothing and did not find the missed defect.

## R8 — hard OCR, 40 images

See `../ocr-stt/README.md`. Neon 0.0%, Carbon 0.0%, Hydrogen 1.1% (digit
additions on vertical text).

## R9 — adversarial review, 8 documents

Four documents with known defects and four correct ones, written earlier by Neon
and Hydrogen.

| Reviewer | Wrong ones fixed | Right ones kept | Batch |
|---|---:|---:|---|
| Carbon | 4/4 | 4/4 | small batches |
| Neon | 3/4 (missed a gap in its own document) | 4/4 | 2 cases/batch; 4-case batches returned "done" with no output twice |

**Decision:** review gates stay on Neon. Carbon was the stronger reviewer here
but no subagent tier reaches Carbon, each batch took ~20 min, and larger batches
failed silently.

## R6 — report writing, 20 cases

See `../report-f12/README.md`. All models at ceiling after grader fixes; no
routing signal.

## Batch-size rules derived

- Carbon: 2–4 tasks per batch, 10 OCR images per batch. Batches of 5 and 13 tasks
  ended with no output.
- Neon adversarial review: at most 2 cases per batch.
- Large batches fail silently: the app shows "done" with no result files. Always
  verify every expected output file exists before counting a batch.

## Routing changes

`model-routing.json` role notes for `plan`, `implementation`, `long_execution`,
`parallel_workers`, `tool_first`, `final_review`, `verdict_review` carry these
numbers. No model, fallback or gate changed. Commit `2b13e2a` (2026-11-29).

## Files

- `model-routing.md` — the full routing + measurement document (verbatim,
  370 lines, 2026-12-02 state). Sections: pixel-art, Gemini app measurements,
  verdict rule v3, Argon medium vs high, implementation arms, 100-case verdict,
  100-case limits, STT. Its relative links (`../skills/...`, `../scripts/...`)
  point into the LazyNeon repo and do not resolve inside this archive.
- `lazyneon-summary-1129.md` — Korean summary of R1–R9.
- `lazyneon-test-plan-1127.md` — the test plan and app operating constraints.

## Limits

Small n (13, 40, 20, 8), one run per case, app thinking level not settable,
timings are wall-clock estimates.