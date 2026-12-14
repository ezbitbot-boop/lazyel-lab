# Gemini 3.8 Flash

Session default from 2026-09-04. Removed from Antigravity on 2026-11-30 along
with Argon; Flash-Lite was never in the model table.

## Evidence

- `bdc1470` (2026-09-03) adds the 3.8 Flash context budget and catalog tiers.
- `9d7c837` (2026-09-04) retargets the session default to 3.8 Flash.
- ROADMAP live log (2026-08-29/30) is labelled "Antigravity + Gemini 3.8 Flash".
- 0.7.1/0.8.0 kept 3.8 as the workhorse with Claude 5.5 as a final-verdict lane.
- 2026-11-26 Neon docs note 3.8 and Argon leave Antigravity on 11-30.

## Measured numbers

| Area | Result | Source |
|---|---|---|
| Korean STT, 20 synthetic clips | natural CER 0.0%, numbers 100%, 2.2% all-clip | `benches/ocr-stt/` |
| Korean STT, 13 real clips | raw CER 0.3%, normalized 0.0%, 28/28 numbers | `benches/ocr-stt/` |
| Host workflows | 8 scenario rows PASS; 16/16 acceptance | `benches/lazyantigravity-release/` |

No OCR score and no verdict score for 3.8 specifically. It was the host workhorse,
not a gate model in the Neon era.

## Failure modes / limits

- 200k conservative context budget in `post-compact-budget.ts`; the host's real
  limit was not measured.
- Session UI model cannot be forced by the plugin; users could run other models.
- STT advantage over Argon was a notation difference on real speech, not an
  accuracy difference.

## Routing position

Ended with the model: no longer available in Antigravity after 2026-11-30.