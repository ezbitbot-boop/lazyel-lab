# Report writing F12 — 20 cases (2026-11-27)

A task-type check: write a forensic report from a case file, then score format,
facts, traps and invented facts.

## Corpus and grader

- 20 F12 cases from the synthetic dummy core. Each case has `case.txt`,
  `task.md`, `template.md` and an `expected/` directory.
- Labels and taxonomy: `TAXONOMY.md`; calibration notes in `CALIBRATION.md`.
- Grader defects found and fixed during the round:
  1. The grader required a sentence that contradicted the instruction.
  2. It required KST when the prompt did not specify a timezone.
  3. Two further pattern mismatches made correct answers fail.
  After the fixes, all three models are perfect. The earlier low scores were
  grader bugs, not model failures.

## Results (after grader fixes)

| Model | Format | Facts | Traps (original → fixed) | Invented facts |
|---|---:|---:|---:|---:|
| Neon | 620/620 | 135/135 | 43 → 90/90 | 0/371 |
| Hydrogen | 620/620 | 135/135 | 43 → 90/90 | 0/371 |
| Carbon | 620/620 | 135/135 | 41 → 90/90 | 0/405 |

Every model is at ceiling once the grader is correct, so this set gives no
routing signal. That is the result: do not route on F12.

## Files

- `TAXONOMY.md`, `CALIBRATION.md`, `README.md` — label definitions and generator
  notes (from `lazy-dummies-v2`, the successor corpus).
- `validator-run-2026-11-29.txt` — corpus validator output.
- The 20 case bundles are not copied (they live in `shared/lazyneon-f12`).

## Rerun

Run each case with `task.md` unchanged, no extra instructions, then score against
`expected/` with the fixed grader. Keep the raw outputs; the value here is that
the grader changed, so old scores are not comparable.

## Limits

- n=20, one run per case, synthetic.
- The trap count moved from 43 to 90 when the grader was fixed; only the fixed
  number is meaningful.