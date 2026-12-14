# ULW evidence contract — gap-free verification before completion

**Changed:** `components/ulw-loop` completion gate and the evidence-envelope
drafter (`ulw-loop evidence-draft`). A checkpoint completes only when the evidence
is `verified` with zero `unreadRanges`, `unknowns` and `inferences`; otherwise the
run goes to `needs_user_decision`. `readRanges` and file checksums are re-verified
against disk; ledger-sourced files/commands are scaffolded, not hand-assembled.

**Date:** 2026-08-22 → 2026-09-10 (enforcement hardened across commits), shipped in
0.7.0 (2026-08-29).

**Repo:** `owner-org/LAZYANTIGRAVITY` commits `b04d849` (2026-08-22),
`aae7724` (2026-09-10), `3c305b7`; contract in
`benches/lazyantigravity-release/EVIDENCE_VERIFICATION_SUMMARY.md`.

**Test that justified it:** live `/ulw` runs hand-assembled checksums and line
ranges, which admitted placeholder evidence; and agents edited after compaction
without re-reading, introducing nonexistent identifiers. Reproduction: the
2026-08-30 orchestration run, 16/16 items reproduced on a fresh `/tmp`.

**Measured:** consensus transport end-to-end PASS (4 personas → aggregate =
consensus_passed); checkpoint failed closed into `needs_user_decision` before the
round. `appendRunEvent` cost 13 → 61 ms/append growth removed; after the fix
~9 ms flat at 100–1200 events.

**Limit:** command execution binding is self-reported; only file checksums and
read ranges are disk-verified (`ROADMAP.md` open item 9).