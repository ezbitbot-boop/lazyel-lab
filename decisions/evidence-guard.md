# Evidence guard — block writes to evidence, including bypass spellings

**Changed:** `evidence_guard.mjs` / `hallucination_guard.mjs` in
`lazyargon-workspace` block write/delete access to a case evidence tree. The
allowlist is read-only; paths are normalized for Hangul NFC/NFD, case and shortcut
forms. The block set covers PowerShell method calls (`(Get-Item x.evtx).Delete()`,
`[IO.File]::WriteAllText`), `-enc` encoded commands, NTFS ADS (`x.evtx::$DATA`),
8.3 short names (`APP~1.EVT`) and abbreviated flags (`--outp`, `-oC:\...`).

**Date:** 2026-10-14 → 2026-11-03.

**Repo:** `lazyargon-workspace` `67f90dc` (initial build), with the bypass
hardening through 2026-11-03.

**Test that justified it:** the bypass spellings above were observed to evade the
first regex set in a local evidence session. The same work fixed two related
failure modes: PreToolUse stdin deadline handling (50 ms was too short; 1500 ms
with early resolve + `stdin.pause()` + `timer.unref()`), and transcript tail reads
capped at 5 lines / 32 KB so an 8,700-turn session cannot blow the hook deadline.
NTFS parsers that returned 0 records on a truncated file now exit non-zero.

**Evidence:** `timeline/lazyargon-gemini4-argon.md` (guard descriptions);
`benches/lazyantigravity-release/README.md` (guard pack family). Raw sessions and
case identifiers are excluded from this archive.

**Limit:** a deny-list is not a proof of confinement; the OS-level lock (macOS
`uchg`, Windows read-only + ACL) is the second layer. Windows ACLs were an open
item (`ROADMAP.md` item 10).