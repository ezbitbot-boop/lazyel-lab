# Gemini 4 Neon

Official ID `gemini-4-neon`. Thinking levels LOW/MEDIUM/HIGH/XHIGH; `MINIMAL` and
`thinking_budget` return HTTP 400. In Antigravity the context is 512K tokens; the
1,048,576 unified limit applies to direct API calls.

## Strengths (measured)

| Area | Result | Source |
|---|---|---|
| Verdict rule v3, 120 unseen cases | 107/120, 0 missed fails, 0 invented citations | `benches/verdict-120/` |
| B60 baseline | 50/60, later 57/60 after the prompt change | `benches/verdict-b60/` |
| Hard OCR, 40 images | CER 0.0%, 458/460 numbers, 0 invented lines, 40 images at once | `benches/ocr-stt/` |
| Report F12 | 620/620 format, 135/135 facts, 90/90 traps, 0 invented facts | `benches/report-f12/` |
| R7 hard tasks alone | 11/13 | `benches/app-r7-r9/` |
| Pixel art round 1 | 23/24; items/icons/portraits strong | `benches/pixel-art/` |
| Pixel art round 2 | overall 81.5 (1st of 5); round 3 single 74.0 | `benches/pixel-art/` |
| Speed | ~4 min for 60 verdict cases; 36 min for 6 pixel cases | bench logs |

## Failure modes

- **Over-severity:** `flag → fail` 11/120 under v3. Flag items such as unproven
  metadata or disguised `verified` markers read as violations.
- **Own-document blindness:** adversarial review fixed 3/4 known defects; missed
  a gap in a document it had written.
- **Batch fragility:** adversarial review batches above 2 cases returned "done"
  with no output twice.
- **Photo conversion:** 0% blind on photo→pixel in round 3 (weakest area).
- **Host tiers unmeasured:** all numbers are app-only; `/ulw` tiers are
  `[미측정]`.
- **No subagent reaches Neon:** `pro` runs as Hydrogen; Neon-only gates refuse to
  delegate in a non-Neon session.

## Routing position

Gates (plan, final review, security, forensic verdict, sensitive), default
implementation, OCR/STT tool-first, judgment, single-drawing pixel art. Medium is
used for count/extract, mechanical and transcription work; high for gates.

## Caveats

Small n, one run per case, app default thinking level. Do not transfer these
numbers to the Antigravity host.