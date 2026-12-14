# GPT-6.2 Astra

Comparison model and blind judge, not a Lazy-served model. Ran through Codex
(`codex exec`), no network.

## Strengths (measured)

| Area | Result | Source |
|---|---|---|
| Verdict 120, v3 rule | 107/120 (tied with Neon), 0 missed fails, 0 invented citations | `benches/verdict-120/` |
| B60 | 51/60; b60b 58/60 | `benches/verdict-b60/` |
| B60 independent run | 58/60 in the s120v3-style run record | `benches/verdict-120/` |
| Speed | ~2 min for 60 verdict cases; 8.5 min for 24 pixel tasks | bench logs |
| Pixel art | 23/24 round 1; round 3 71.7 overall at 7 min / $1.58 — fastest and cheapest | `benches/pixel-art/` |
| Judging | 93% position consistency; judge agreement with Opus κ=0.35 | `benches/pixel-art/` |

## Failure modes

- **Photo conversion:** 0% blind win rate in pixel-art round 3.
- **Verdict over-severity:** same `flag → fail` pattern (11/120 at v3).
- **Paid API:** round 3 cost $1.58 for 6 cases; used opt-in only.
- **As judge and entrant:** Astra's own scores and its judging are not independent.

## Role in the archive

Astra is the cross-check model: it re-ran the 60- and 120-case verdict sets
independently, which is how the B60 ambiguity was confirmed. It is also one of the
two blind pixel-art judges.

## Caveats

Results are from Codex runs on this machine, not the Gemini app; prompts and
tooling differ from the Gemini arms.