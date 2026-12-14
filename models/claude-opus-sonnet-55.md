# Claude Opus 5.5 / Sonnet 5.5

Used as the scarce final-verdict lane and as a pixel-art judge/model. Claude 4.6
was retired on 2026-10-03 and replaced by 5.5 low/medium/high tiers.

## Measured / observed

| Area | Result | Source |
|---|---|---|
| Pixel art round 3 | Opus 76.0 overall (3rd), 1st on photo→pixel, 3rd on portrait, weak on forest background (8% blind) | `benches/pixel-art/` |
| Pixel art text-model run | Opus 21/24 strict, 44.3 min, 250.9k output tokens | `benches/pixel-art/` |
| Judge | Opus judge rated Opus 64.4 vs Astra's 50.9 — self-family bias likely | `benches/pixel-art/` |
| Routing | one final-verdict lane inherits on Claude sessions to preserve quota; standard verify lanes stay on Gemini `pro` | `decisions/model-profile-switching.md` |

## Failure modes / risks

- **Self-preference as judge**: Opus and Astra were both entrants in the pixel
  rounds; their scores are not independent.
- **Quota**: Claude sessions are scarce; the routing keeps only the single
  final-verdict lane on Claude.
- **No verdict/forensic pass-rate table** for Opus 5.5 in this archive. The
  Claude 5.5 change was a catalog/budget migration, not a measured comparison.

## Role

The model-profile system (`gemini38-claude55`) switched the session default to
Gemini 3.8 Flash with Claude 5.5 as a final-verdict lane. Later Neon routing
removed the Claude dependency from gates; the profile remains for Antigravity
sessions the user runs on Claude.