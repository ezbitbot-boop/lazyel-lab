# Gemini app test environment (2026-11-27 → 12-02)

The app rounds did not run on the Antigravity host. This page records how they
ran, because it bounds what the numbers mean.

## What the app can do

- **Task mode with Connected folders**: reads/edits files inside folders the user
  explicitly adds; no shell; code runs on Google's remote computer.
- Available in South Korea per Google's task help pages.
- Computer use (driving Mac apps) was US/English-only and excluded.
- No hooks: evidence guards, write guards and Stop guards cannot run in the app.
- Thinking level is not settable; all app numbers are at the default level.

Source: `shared/gemini-local-options-20261127.md` (summarised, not copied because
it contains account-specific status). The capability facts are Google help pages;
hands-on behaviour was `[UNVERIFIED]` at the time except where a round observed
output files.

## Operating rules used

- One Task per case; prompt is "read TASK.md in this folder and do it".
- Copy only the task folders into the connected folder; never `truth/` or graders.
- Normal batch = 3 concurrent tasks; 15 is the app limit and was not saturated.
- No scheduled runs overlapping a parallel batch.
- Synthetic corpora only; no real case material in any connected folder.
- Large batches can show "done" with no output. Verify every expected file.

## Skills used in app rounds

`gemini-skills/` holds the Korean skill texts (8 skills) as run in the app:
`stt-ko`, `ocr-ko`, `evidence-verdict-ko`, `forensic-report-ko`,
`humanize-korean`, `work-discipline-ko`, `daily-ai-scan`, `acorn-review`.
Skill text only; no runtime, no scripts.

## Files

- `gemini-skills/*/SKILL.md` — verbatim skill text.
- `../ocr-stt/README-app-set.md` — task packaging and grader for the app set.

## Not found

A "Krypton bench plan" referenced by the harvest brief does not exist in any
searched sandbox path (`rg -i krypton shared work/lazyel-plan` returned nothing).
Listed in `sources.md` as missing, not guessed.