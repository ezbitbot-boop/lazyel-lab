# 도트(픽셀아트) 24문제 — 7모델 + Sol+super 최종 (2026-11-30)

채점: work/pixelart-bench/scorer.py (동일 기준). 시트: shared/pixelart-contact/<model>.png, 모음 all-8.jpg.

| 모델 | 통과 | 아이콘 6 | 사진 5 | 캐릭터 8 | 타일 5 | 실패 사유 |
|---|---:|---:|---:|---:|---:|---|
| Sol (GPT 6.2) | 24 | 6 | 5 | 8 | 5 | — |
| Hydrogen (Gemini) | 24 | 6 | 5 | 8 | 5 | — |
| Sol+super | 24 | 6 | 5 | 8 | 5 | — (변환 SSIM 0.995 vs Sol 0.917, 32분 vs 13분) |
| Neon (Gemini) | 23 | 6 | 5 | 8 | 4 | 벽돌 타일 이음매 x·y |
| Astra (Codex) | 23 | 6 | 4 | 8 | 5 | 색 재현 1 |
| Carbon (Gemini) | 22 | 6 | 4 | 8 | 4 | 벽돌 타일 이음매 y, 과일 그릇 색 재현 |
| Fable | 22 | 6 | 5 | 7 | 4 | 이음매 x·y, 배경 투명 |
| Opus | 21 | 6 | 4 | 7 | 4 | 이음매 x·y, 배경 투명, 색 재현 |

공통 약점: 이어 붙이는 타일(t02-brick)과 사진 색 재현(p04-fruit-bowl).
Gemini 3종은 앱 Task 모드로 수동 투입(묶음 4문제), Neon b6·Carbon b5·b6은 11-30 05:5x~06:40.
