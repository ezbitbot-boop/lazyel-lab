# Fable 5.2, GPT-6.2 Sol, Sol+super

Paid/alternative image models tested in the pixel-art bench. Fable and Astra are
opt-in only; Sol is a local Codex model.

## Pixel-art results

| Model | Round 1 (24) | Round 2 overall | Round 3 overall | Time / cost |
|---|---:|---:|---:|---|
| Fable 5.2 | 22 | not in round-2 pool | **86.9** (1st) | 109 min, $45.71 for 6 cases |
| Sol | 24 | 73.0 | 66.4 | 13.2 min / 24 tasks |
| Sol+super | 24 | 73.9 | 68.2 | 32 min, SSIM 0.995 |
| Opus 5.5 | 21 | not in pool | 76.0 | 44.3 min / 24 tasks |

## What each is good for

- **Fable:** highest overall pixel-art quality; 1st on game kit and background,
  2nd on photo/portrait/items. Slow and expensive. Never started automatically.
- **Sol:** fast and cheap, strict-passes all 24 round-1 tasks, but no top area in
  round 2; 4th on portrait.
- **Sol+super:** conversion quality (SSIM 0.995 vs 0.917), wins the walk animation
  in round 2, but 32 min vs 13 min.

## Decision

Routing keeps them out of the default path. Fable or Astra are used only when the
user's setup has them and the user asks; a paid run is never started
automatically (`decisions/pixel-art-two-stage.md`).

## Caveats

n=6 quality cases, one run each; Fable/Opus runner was stopped externally at
00:32Z and remaining cases were rerun; interrupted time excluded (except partial
work). Judge pool includes the models being judged.