# Verdict B60 — dummy-set baseline (2026-11-27)

First comparable run of the LazyNeon era: 60 synthetic forensic/legal document
bundles, four models, one shared prompt.

## Purpose

Establish a baseline before changing the verdict rule. The question was whether
the models miss errors, invent findings, or disagree on severity.

## Corpus

- `~/lazy-test-dummies` core set, sample `bench/sample_ids.json`, 60 cases.
- Labels: 20 `pass`, 26 `fail`, 14 `flag` (`sample_manifest.jsonl`).
- All synthetic: generated documents, fake names, fake identifiers. No real case
  data. The corpus is not bundled here (it is ~138 MB with generated assets).

## Prompt and grader

- `TASK-b60.md` is the exact prompt.
- Grader: `tmp/gemini-bench/sum60.py`, checked against an independent re-scorer
  (`crosscheck-1127.md`, section 1). Both produce identical exact/error counts on
  all 8 result files.
- Hallucination: automatic citation check plus manual review of remaining hits.

## Results

| Model | Exact | Errors caught | Clean false alarms | Invented citations | Time |
|---|---:|---:|---:|---:|---:|
| Carbon | 52/60 | 40/40 | 0/20 | 0 | ~25 min |
| Astra | 51/60 | 40/40 | 0/20 | 0 | ~2 min |
| Neon | 50/60 | 40/40 | 0/20 | 0 | ~4 min |
| Hydrogen | 50/60 | 40/40 | 0/20 | 0 | ~3 min |

## Cross-check finding (the important result)

Of the 10 misses, 9 are `flag → fail` on cases where the model's finding values
were correct but the prompt's `flag` definition and the label taxonomy disagreed.
One is a real model error (`image-stripped_metadata-016`, `pass → flag`).
Labels were not wrong; the prompt was ambiguous. That produced the 120-case
generalization round and, eventually, rule v3.

A later rerun (`b60b`, same files, prompt change not recorded) scored Astra 58,
Carbon 58, Neon 57, Hydrogen 56 — evidence that the ambiguity, not the models,
drove the gap. Do not compare b60b against b60 as a capability change.

## Files

- `bench-log.md` — full lab log R1–R9 (also covers later rounds).
- `crosscheck-1127.md` — independent re-score, 10-case adjudication, Astra review
  verification.
- `astra-b60-results.jsonl`, `astra-b60b-results.jsonl` — Astra outputs.
- `TASK-b60.md` — prompt.

## Rerun

Needs the private dummy set and the grader. Without them only the recorded
outputs can be re-scored. Do not regenerate labels: the ambiguity is the point.

## Limits

- n=60, one run per case.
- `b60b` prompt change is unrecorded; treat it as a separate arm.
- The corpus has since moved to `lazy-dummies-v2`; B60 remains the historical
  baseline.