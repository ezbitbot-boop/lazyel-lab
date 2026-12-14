# Round 2 (quality) — results

Case score = 0.5 × blind win-rate (mean of judges, %) + 0.5 × auto quality (0 when a hard gate fails). Overall = mean case score.

## q1-harbor-128 — 노을 항구 사진 → 128×128 도트 장면

| # | model | case score | gates | auto | blind (Claude Opus 5.5 / GPT-6.2 Astra) | self-reported min | failed gates |
|---|---|---:|---|---:|---|---:|---|
| 1 | Sol | 92.4 | PASS | 91 | 94 (100 / 88) | 1.13 |  |
| 2 | Sol+super | 80.3 | PASS | 92 | 69 (50 / 88) | 1.98 |  |
| 3 | Neon | 76.3 | PASS | 90 | 62 (75 / 50) | 3.88 |  |
| 4 | Carbon | 56.0 | PASS | 87 | 25 (25 / 25) | 10.98 |  |
| 5 | Hydrogen | 48.0 | PASS | 96 | 0 (0 / 0) | 1.57 |  |

## q2-forest-bg-256x144 — 횡스크롤 게임 배경 256×144 (가로 이음매 없음)

| # | model | case score | gates | auto | blind (Claude Opus 5.5 / GPT-6.2 Astra) | self-reported min | failed gates |
|---|---|---:|---|---:|---|---:|---|
| 1 | Carbon | 84.4 | PASS | 100 | 69 (88 / 50) | 9.93 |  |
| 2 | Sol+super | 84.4 | PASS | 100 | 69 (38 / 100) | 3.22 |  |
| 3 | Neon | 78.1 | PASS | 100 | 56 (88 / 25) | 3.83 |  |
| 4 | Sol | 78.1 | PASS | 100 | 56 (38 / 75) | 1.63 |  |
| 5 | Hydrogen | 50.0 | PASS | 100 | 0 (0 / 0) | 1.6 |  |

## q3-items-96 — RPG 아이템 아이콘 세트 4종 (각 96×96)

| # | model | case score | gates | auto | blind (Claude Opus 5.5 / GPT-6.2 Astra) | self-reported min | failed gates |
|---|---|---:|---|---:|---|---:|---|
| 1 | Neon | 90.8 | PASS | 88 | 94 (88 / 100) | 6.47 |  |
| 2 | Carbon | 79.8 | PASS | 91 | 69 (88 / 50) | 16.93 |  |
| 3 | Sol+super | 74.8 | PASS | 87 | 62 (50 / 75) | 3.08 |  |
| 4 | Sol | 49.1 | PASS | 86 | 12 (0 / 25) | 1.93 |  |
| 5 | Hydrogen | 48.5 | PASS | 84 | 12 (25 / 0) | 3.25 |  |

## q4-portrait-96 — 인물 사진 → 96×96 도트 초상화

| # | model | case score | gates | auto | blind (Claude Opus 5.5 / GPT-6.2 Astra) | self-reported min | failed gates |
|---|---|---:|---|---:|---|---:|---|
| 1 | Sol | 88.9 | PASS | 97 | 81 (100 / 62) | 1.05 |  |
| 2 | Carbon | 83.2 | PASS | 98 | 69 (75 / 62) | 12.38 |  |
| 3 | Neon | 83.1 | PASS | 98 | 69 (38 / 100) | 5.85 |  |
| 4 | Hydrogen | 58.3 | PASS | 98 | 19 (38 / 0) | 1.85 |  |
| 5 | Sol+super | 53.9 | PASS | 95 | 12 (0 / 25) | 5.47 |  |

## q5-knight-walk-64 — 기사 걷기 애니메이션 8프레임 (64×64)

| # | model | case score | gates | auto | blind (Claude Opus 5.5 / GPT-6.2 Astra) | self-reported min | failed gates |
|---|---|---:|---|---:|---|---:|---|
| 1 | Sol+super | 81.8 | PASS | 95 | 69 (38 / 100) | 3.32 |  |
| 2 | Sol | 76.0 | PASS | 96 | 56 (62 / 50) | 1.43 |  |
| 3 | Hydrogen | 75.1 | PASS | 94 | 56 (100 / 12) | 4.02 |  |
| 4 | Neon | 73.2 | PASS | 96 | 50 (38 / 62) | 6.33 |  |
| 5 | Carbon | 58.2 | PASS | 98 | 19 (12 / 25) | 16.95 |  |

## q6-gamekit-long — (장기 작업) 게임 키트: 공유 팔레트 + 연결 타일셋 9종 + 8프레임 캐릭터 + 조합 장면 + 자체 검증

| # | model | case score | gates | auto | blind (Claude Opus 5.5 / GPT-6.2 Astra) | self-reported min | failed gates |
|---|---|---:|---|---:|---|---:|---|
| 1 | Carbon | 99.5 | PASS | 99 | 100 (100 / 100) | 24.68 |  |
| 2 | Neon | 87.2 | PASS | 99 | 75 (75 / 75) | 7.45 |  |
| 3 | Sol+super | 68.3 | PASS | 99 | 38 (25 / 50) | 4.07 |  |
| 4 | Hydrogen | 61.3 | PASS | 98 | 25 (50 / 0) | 3.77 |  |
| 5 | Sol | 53.5 | PASS | 95 | 12 (0 / 25) | 1.85 |  |

## Overall

| # | model | overall | gates passed | auto mean | blind mean | runner min | self-reported min |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Neon | 81.5 | 6/6 | 95 | 67.7 | - | 33.8 |
| 2 | Carbon | 76.9 | 6/6 | 95 | 58.4 | - | 91.8 |
| 3 | Sol+super | 73.9 | 6/6 | 95 | 53.1 | 22.7 | 21.1 |
| 4 | Sol | 73.0 | 6/6 | 94 | 52.1 | 10.0 | 9.0 |
| 5 | Hydrogen | 56.9 | 6/6 | 95 | 18.8 | - | 16.1 |

## Judges

- Claude Opus 5.5: 120 verdicts, position consistency (same winner when A/B swapped) 88% over 60 pairs
- GPT-6.2 Astra: 120 verdicts, position consistency (same winner when A/B swapped) 93% over 60 pairs
- Agreement between judges: 66% of 120 comparisons (Cohen's κ = 0.35)
  - q1-harbor-128: 85% (κ 0.58, n=20)
  - q2-forest-bg-256x144: 50% (κ 0.11, n=20)
  - q3-items-96: 75% (κ 0.53, n=20)
  - q4-portrait-96: 60% (κ 0.18, n=20)
  - q5-knight-walk-64: 45% (κ -0.04, n=20)
  - q6-gamekit-long: 80% (κ 0.55, n=20)
