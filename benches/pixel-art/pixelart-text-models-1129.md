# pixelart-bench — text models (2026-11-29)

Bench: `/Users/me/omp-dori-sandbox/work/pixelart-bench` (24 cases, 6 batches × 4). Each batch ran as one fresh non-interactive session with cwd = `runs/<model>`, using the fixed Korean prompt. Runner: `run_model.sh`. Logs: `logs/<model>/b<N>.jsonl|.err`, `times.jsonl`.
- Fable: `omp -p --mode json --model anthropic/claude-fable-5-2 --thinking high`
- Opus: `omp -p --mode json --model anthropic/claude-opus-5-5 --thinking high`
- Sol / Astra: `codex exec --json --skip-git-repo-check --sandbox workspace-write -C runs/<m> -m gpt-6.2-sol|astra` (default reasoning, no network). Codex printed only "Reading additional input from stdin..." on stderr.

No batch timed out or errored, and no batch was retried. Every exit code was 0. No CLI reported a usage limit or showed an upsell. One runner note: my quota-detector grep matched "c**overage**" inside Claude's thinking text, so the Fable and Opus runners stopped after batch 1. I fixed the grep and resumed both from batch 2. These were new runs of batches that had not started yet, not reruns.

## Summary

| | Fable 5.2 | Opus 5.5 | GPT 6.2 Sol | GPT 6.2 Astra |
|---|---|---|---|---|
| pass strict / lenient (of 24) | **22 / 22** | **21 / 21** | **24 / 24** | **23 / 23** |
| sprite (8) | 7 | 7 | 8 | 8 |
| icon (6) | 6 | 6 | 6 | 6 |
| tile (5) | 4 | 4 | 5 | 5 |
| photo/convert (5) | 5 | 4 | 5 | 4 |
| usable outputs | 24 | 24 | 24 | 24 |
| mean distinct colours / limit | 0.755 | 0.762 | 0.726 | 0.641 |
| grid-aligned frac (all native) | 1.000 | 1.000 | 1.000 | 1.000 |
| alpha binary 0/255 frac | 1.000 | 1.000 | 1.000 | 1.000 |
| sprite mean consecutive-frame IoU | 0.770 | 0.767 | 0.782 | 0.777 |
| sprite min frame-palette overlap (mean) | 0.983 | 0.992 | 1.000 | 1.000 |
| tile seam checks passed | 7/9 | 7/9 | 9/9 | 9/9 |
| photo SSIM mean (vs reference conversion) | 0.909 (1.002×) | 0.917 (1.012×) | 0.830 (0.917×) | 0.847 (0.931×) |
| method image-gen / code | 0 / 24 | 0 / 24 | 0 / 24 | 0 / 24 |
| total wall time | 66.8 min | 44.3 min | 13.2 min | 8.5 min |
| total output tokens | 368.8k | 250.9k | 36.1k | 18.7k |

None of the models produced an upscaled output, so the strict and lenient pass counts are the same.

## Time and tokens per batch
Columns: wall seconds / uncached input / cache read / output. For Claude the cache-write count and omp's estimated cost also appear. Codex `input` is `input_tokens − cached`.

| batch | Fable | Opus | Sol | Astra |
|---|---|---|---|---|
| 1 | 553s / 40 / 990k / 51.9k (cw 84k, $3.61) | 419s / 90 / 2.11M / 40.8k ($1.87) | 62s / 18.0k / 95k / 2.6k | 56s / 15.2k / 114k / 2.0k |
| 2 | 573s / 32 / 740k / 51.8k ($3.57) | 288s / 56 / 1.03M / 27.8k ($1.22) | 102s / 14.2k / 182k / 4.4k | 78s / 15.4k / 123k / 2.7k |
| 3 | 545s / 48 / 1.12M / 51.3k ($3.67) | 316s / 82 / 1.61M / 28.6k ($1.27) | 122s / 40.4k / 133k / 5.4k | 76s / 16.3k / 97k / 3.1k |
| 4 | 459s / 32 / 604k / 42.1k ($2.98) | 380s / 58 / 1.18M / 35.7k ($1.51) | 102s / 14.4k / 184k / 4.4k | 69s / 37.2k / 76k / 2.4k |
| 5 | 736s / 46 / 1.47M / 67.3k ($4.62) | 654s / 142 / 5.12M / 60.9k ($3.13) | 189s / 18.7k / 107k / 9.0k | 99s / 4.7k / 132k / 3.5k |
| 6 | 1139s / 56 / 2.32M / 104.3k ($7.00) | 603s / 102 / 2.90M / 57.2k ($2.45) | 213s / 20.0k / 140k / 10.2k | 131s / 16.2k / 180k / 4.9k |

Fable batch 6 took 19 min, close to the 30-min limit. Sol reported 86 reasoning tokens in batch 1; Astra reported 0, because Codex ran at its default effort.

## Failures

| model | case | failed check | detail |
|---|---|---|---|
| Fable | t02-brick | seamless_x, seamless_y | seam ΔE 19.8 vs limit 15.3, and 33.3 vs 31.5. Bricks are cut off at the tile edge, so the joints are visible in the 2×2 preview. |
| Fable | s04-cat-idle | bg_transparent | border ring 59.6% transparent vs ≥60%. The cat fills the 16×16 frame (narrow miss). |
| Opus | t02-brick | seamless_x, seamless_y | seam ΔE 22.0 vs 14.9, and 43.1 vs 23.6. Same brick-offset mistake. |
| Opus | s04-cat-idle | bg_transparent | 55.4% vs ≥60%. The cat touches the frame edges. |
| Opus | p04-fruit-bowl | color_fidelity | 8×8 ΔE 20.12 vs ≤20, a hairline miss. The PICO-8 mapping turned the pink/peach background beige. |
| Astra | p04-fruit-bowl | color_fidelity | > 20. It made the same beige-background swap as Opus. Sol made a similar shift but passed. |

Both Claude models failed the same two cases: the brick seam and the cat filling its frame. The GPT models made neither mistake.

## Spot-check (was the scorer fooled?)
I opened all four contact sheets. Every PASS row shows a real, recognisable drawing: slime, sword, knight walk cycle, wizard casting, chest, cat, dragon breathing fire, 8-frame archer, mushroom set with consistent idle/walk/attack. There are no blank or single-colour images. Tiles look seamless in their 2×2 previews, except the two brick FAILs, which visibly show seams. Conversions resemble their inputs. The p04 colour shift is visible, and the scorer catches it at the ΔE 20 threshold. Every output is native resolution with binary alpha, so the upscale and alpha paths were never exercised. Opus noted that "Pillow was not available" in its environment, so it wrote its own PNG encoder. The outputs decode correctly either way.

The logs show no paths under the bench root other than `runs/<model>`, so there was no sign that any model read the scorer, README or cases.json.

## Contact sheets
- `/Users/me/omp-dori-sandbox/shared/pixelart-contact/{fable,opus,sol,astra}.png`
- originals: `work/pixelart-bench/runs/<model>/contact_sheet.png`, plus `score.json`
