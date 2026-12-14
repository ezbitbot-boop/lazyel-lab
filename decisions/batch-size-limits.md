# Batch-size limits — large batches fail silently

**Changed:** batch rules in `skills/ulw/SKILL.md` and routing notes:

- Carbon: 2–4 tasks per batch; 10 OCR images per batch.
- Neon adversarial review: at most 2 cases per batch.
- Every expected output file must be verified before a batch counts as done.
- Wave safety: in-flight subagents never exceed the budget line; a "done" lane with
  an empty reply or missing artifact is checked, then rerun once at half the batch.

**Date:** 2026-11-29 (documented), 2026-11-30 (wave-safety).

**Repo:** LazyNeon `2b13e2a` (measurements + batch rules), later wave-safety commits.

**Test that justified it:** the app returns "done" with no result files on large
batches. Carbon's 5-task and 13-task batches produced no output; 2–4 tasks
completed (~20 min each). Neon's 4-case adversarial batches did the same twice.
Wave tests added 429 backoff (max 2 retries, ~30 s / ~60 s, cap halved).

**Evidence:** `benches/app-r7-r9/README.md`, `benches/ocr-stt/README.md`.

**Limit:** this is an app/Task-mode behaviour; the Antigravity host may have a
different failure mode. The rule is conservative by design.