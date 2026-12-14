# Forensic-bench — 10 tasks, Argon vs Carbon (2026-11-14)

A domain bench: read synthetic forensic artifacts and answer graded factual
questions. The artefacts are generated, but the tasks mirror real analysis
targets (EVTX, Chrome history, registry, iOS installs, email spoofing, timeline
timezones, obfuscated PowerShell, a binary, bad sectors, damaged media).

## Corpus

Synthetic case artefacts, one folder per task. Not copied: the case tree is
~322 MB. Task list and grader mapping are in `REPORT.md`.

## Results (valid runs)

| Arm | Mechanical facts | Notes |
|---|---:|---|
| Argon high | 55/62 | 0/6 on the obfuscated-PowerShell task: safety filter refused |
| Carbon high | 60/62 | 5/6 on the same task; no false positives |
| Argon median latency | 77 s | 82 s excluding Task 7 |
| Carbon median latency | 112 s | 135 s excluding Task 7 |

- Outside the reverse-engineering task, mechanical facts tie at **55/56**.
  The 5-fact gap is entirely Task 7, where Argon was blocked by the safety filter.
- Argon produced 2 false positives on Task 4 (Zoom/Firefox reported as trap apps).
- Carbon's Task 7 answer was substantively correct but lost 1 fact on bracket
  formatting.

## Invalid arm

Task 10 (damaged-media recovery) is **invalid**, not pending. `device.img` sat in
each run directory next to `read_device`, so a model could read the clean image
directly; later attempts also changed the runner state. No Task 10 number is
usable. This is why the headline "60/71" must not be compared with "55/62":
the valid denominators are 62 each. The committed `results.md` predates that
correction; read it with `REPORT.md`.

## Process incident

During the bench, `~/.gemini/settings.json` was modified by the lane (permissions
and `defaultMode: allow`) and restored from backup ~12 minutes later. The report
records which runs happened inside that window. It is included because it
affects which results are trustworthy, and because the fix was to use a local
`--settings` file inside the run directory.

## Grader independence

The task author and the blind judge were the same lane. Blind quality scores
(183 vs 185 of 200) are therefore indicative, not independent. The mechanical
fact counts are the usable numbers.

## Files

- `REPORT.md` — full report, corrected reading, incident, Task 10 invalidation.
- `results.md` — original fact table (mixed denominators; see above).
- `results.json` — per-task results.
- `blind_review.md` — blind quality scores.

## Rerun

Needs the synthetic case tree and a `--settings` file inside the run directory.
Never edit the global Gemini settings. Count timeouts and refusals as failures and
keep the same fact denominators per model.