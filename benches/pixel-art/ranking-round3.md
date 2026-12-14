# Pixel-art round 3 — Neon 초안 + Carbon 검토, 그리고 Fable/Opus/Astra 단독

채점은 라운드 2와 같다: 케이스 점수 = 0.5 × 블라인드 승률(두 판정 평균, %) + 0.5 × 자동 품질(관문 실패 시 0). 블라인드 판정은 같은 패널·같은 JUDGE.md·같은 판정 모델(Claude Opus 5.5, GPT-6.2 Astra)로, 새 참가자가 낀 쌍만 새로 판정하고 라운드 2 참가자끼리의 쌍은 라운드 2 판정을 그대로 합쳤다(10명 풀, 케이스당 45쌍 × set1/set2).

- **A: Neon→Carbon fix** = 라운드 2 Neon 결과를 초안으로 Carbon이 검토하고 고친 최종본을 직접 저장.
- **B: Neon→Carbon critique→Neon** = Carbon이 수정 지시(≤8개)만 쓰고, Neon이 그 지시로 자기 초안을 고침.
- 주의: Opus와 Astra는 판정 모델이면서 참가자다(자기 계열 편향 가능). 판정 모델별 점수를 따로 적었다.

## 요약 (한국어)

**질문: "네온으로 만들고 카본으로 검토"가 나은가?** — A안(Carbon이 Neon 초안을 받아 직접 고쳐 저장)은 **예**, B안(Carbon은 지적만, Neon이 고침)은 **아니오**.

- A안 종합 **82.5** vs Neon 단독 74.0(+8.5) / Carbon 단독 73.9(+8.6). 블라인드 맞대결: A vs Neon **19:5**, A vs Carbon **15:9** (24판정씩).
- 이득이 큰 영역: 애니메이션 +21.5, 배경 +15.3, 사진→도트 +12.7, 게임 키트 +5.7. 아이템(−1.2)과 초상화(−2.7)는 Neon 단독과 비슷하거나 약간 손해.
- 시간 비용: Carbon 수정 단계가 케이스당 10~25분(평균 19분)이라 A안 합계 150분, Neon 단독 36분의 약 4배, Carbon 단독 95분의 1.6배(직렬 합 기준).
- Carbon은 6케이스 모두 `redrawn`으로 기록했다. 초안을 조금 고친 것이 아니라 Neon 초안을 참고해 새로 그렸다.
- B안 종합 71.0(Neon 대비 −3.0). 맞대결 B vs Neon 11:13, B vs Carbon 7:17. 초상화(+13.9)에서만 확실히 좋아졌고, 애니메이션(−14.1)·아이템(−9.8)에서는 오히려 나빠졌다. Carbon의 지적 자체는 좌표·색을 짚을 만큼 구체적이었지만, Neon이 지적을 반영하면서 그림을 망치는 경우가 많았다.

**10명 전체 기준**: 1위 Fable 86.9(품질 1위, 대신 109분·$45.7), 2위 A안 82.5, 3위 Opus 76.0, 4위 Neon 74.0, 5위 Carbon 73.9, 6위 Astra 71.7(7분·$1.6), 7위 B안 71.0, 8위 Sol+super 68.2, 9위 Sol 66.4, 10위 Hydrogen 54.4. 관문은 10명 모두 6/6 통과.

**참가자별 잘하는 것 (한 줄)**
- Fable: 전반적 그림 완성도 최고. 게임 키트·배경 1위, 사진·초상화·아이템 2위. 느리고 비싸다.
- A안(Neon→Carbon 수정): 움직임·배경 1위. 품질은 Fable 다음인데 Gemini 구독만 쓴다. 대신 가장 느리다.
- Opus: 사진→도트 1위, 초상화 3위. 숲 배경은 약하다(블라인드 8%). Opus 판정에서 자기 계열 편향 가능성이 있다(Opus 64 vs Astra 51).
- Neon: 아이템·아이콘 1위. 빠르고(36분) 기본기가 고르다.
- Carbon: 장기 게임 키트에 강하다(3위). 사진 변환·걷기는 약하다.
- Astra: 가장 빠르고(7분) 싸다($1.6). 게임 키트·걷기 2위, 배경 3위. 사진 변환은 블라인드 0%로 약하다.
- B안(지적→Neon 수정): 초상화만 1위. 나머지는 Neon 단독보다 못하다.
- Sol+super / Sol: 싸고 빠르지만 상위권 영역이 없다. Sol은 초상화 4위.
- Hydrogen: 관문은 통과하지만 블라인드 최하위.

**LazyNeon 라우팅 제안**
1. 기본은 Neon 단독(빠르고, 아이템·아이콘·초상화는 검토를 붙여도 이득 없음).
2. 애니메이션(스프라이트 시트)·배경/타일·사진→도트·장기 게임 키트처럼 크거나 여러 단계인 작업, 또는 품질이 중요한 납품물은 **Neon 초안 → Carbon 직접 수정(A안)**. 케이스당 약 +19분.
3. Carbon 지적만 받아 Neon이 고치는 B안은 쓰지 않는다.
4. 유료 API를 쓸 수 있고 최고 품질이 필요하면 Fable. 빠르고 싼 기술형 작업(타일 이음매·스프라이트 일관성)은 Astra.

**주의**: 케이스당 1회 실행(n=6)이다. 판정 모델 간 일치도는 κ=0.35로 낮은 편이다. Opus와 Astra는 판정 모델이면서 참가자다. Fable·Opus 러너는 00:32Z에 외부에서 함께 종료되어 남은 케이스만 다시 돌렸고, 중단된 시간은 뺐다. 중단 전에 하던 부분 작업 시간은 포함했다(Fable q4 36분 중 약 11분이 중단 전 시도). A·B 시간은 단계별 직렬 합이다.

## 1) 품질 — 블라인드 판정 승률 (6케이스 평균, %)

| # | 참가자 | 블라인드 평균 | Opus 판정 | Astra 판정 |
|---:|---|---:|---:|---:|
| 1 | Fable | 77.5 | 85.6 | 69.4 |
| 2 | A: Neon→Carbon fix | 68.5 | 73.1 | 63.9 |
| 3 | Opus | 57.6 | 64.4 | 50.9 |
| 4 | Neon | 52.8 | 44.4 | 61.1 |
| 5 | Carbon | 52.3 | 50.9 | 53.7 |
| 6 | Astra | 49.1 | 49.1 | 49.1 |
| 7 | B: Neon→Carbon critique→Neon | 47.7 | 58.3 | 37.0 |
| 8 | Sol+super | 41.7 | 19.4 | 63.9 |
| 9 | Sol | 38.9 | 31.5 | 46.3 |
| 10 | Hydrogen | 13.9 | 23.1 | 4.6 |

## 2) 시간 — 케이스별 벽시계 분 (합계 오름차순)

Gemini: 전송 시각(send log)→케이스 끝(모델 기록) 기준, 같은 배치 둘째 케이스는 앞 케이스 끝부터. 로컬 실행(Sol·Sol+super·Fable·Opus·Astra): 러너 배치 시작→케이스 끝. A = Neon 초안 시간 + Carbon 수정 시간, B = Neon 초안 + Carbon 지적 + Neon 수정(직렬 합).

| # | 참가자 | 합계 분 | q1 | q2 | q3 | q4 | q5 | q6 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Astra | 7.0 | 0.8 | 0.8 | 1.6 | 0.9 | 1.1 | 1.8 |
| 2 | Sol | 9.7 | 1.3 | 1.6 | 2.1 | 1.1 | 1.6 | 2.0 |
| 3 | Hydrogen | 17.4 | 2.0 | 1.6 | 3.6 | 2.0 | 4.2 | 4.0 |
| 4 | Sol+super | 22.0 | 2.2 | 3.2 | 3.3 | 5.6 | 3.5 | 4.2 |
| 5 | Neon | 35.5 | 4.4 | 3.8 | 6.9 | 5.8 | 6.7 | 7.9 |
| 6 | Opus | 65.8 | 18.3 | 4.6 | 8.8 | 12.7 | 12.9 | 8.5 |
| 7 | Carbon | 95.3 | 11.5 | 10.4 | 18.0 | 12.4 | 17.6 | 25.4 |
| 8 | Fable | 108.6 | 20.3 | 9.2 | 14.5 | 36.2 | 15.1 | 13.3 |
| 9 | B: Neon→Carbon critique→Neon | 124.6 | 16.7 | 14.0 | 22.4 | 16.7 | 26.1 | 28.7 |
| 10 | A: Neon→Carbon fix | 149.8 | 22.0 | 14.1 | 30.2 | 24.1 | 26.4 | 33.0 |

## 3) 비용

토큰 단가($/1M, omp pi-catalog 19.0.1 표 — omp가 usage.cost 계산에 쓰는 값): Fable 5.2 in 8 / out 40 / cache-read 0.2 / cache-write 10; Opus 5.5 in 4 / out 20 / cache-read 0.2 / cache-write 5; GPT-6.2 Sol in 2 / out 10 / cached 0.1; GPT-6.2 Astra in 8 / out 40 / cached 0.4 (272k 초과 장문 할증 미반영). omp 실행(Fable·Opus·Sol+super)은 로그의 usage.cost 합, Codex 실행(Sol·Astra)은 turn.completed 토큰 × 단가. Gemini 앱은 토큰 정보가 없어 구독 프롬프트 수로만 적는다(순위 밖).

| # | 참가자 | 비용 |
|---:|---|---:|
| 1 | Sol | $0.61 (in 1,173,922 중 cached 1,052,160 / out 26,544) |
| 2 | Sol+super | $1.43 (in 263,392 / out 58,403 / cache-read 3,235,200) |
| 3 | Astra | $1.58 (in 1,040,575 중 cached 972,928 / out 16,171) |
| 4 | Opus | $19.21 (in 662 / out 355,183 / cache-read 34,485,919) |
| 5 | Fable | $45.71 (in 542 / out 582,907 / cache-read 34,597,758) |
| - | Hydrogen | 구독(Gemini Ultra), 프롬프트 4회 |
| - | Neon | 구독(Gemini Ultra), 프롬프트 4회 |
| - | Carbon | 구독(Gemini Ultra), 프롬프트 4회 |
| - | A: Neon→Carbon fix | 구독(Gemini Ultra), 프롬프트 8회 |
| - | B: Neon→Carbon critique→Neon | 구독(Gemini Ultra), 프롬프트 12회 |

## 4) 정확도 — 관문 통과 + 자동 품질(크기·팔레트·이음매·투명·색 충실도)

| # | 참가자 | 관문 통과 | 자동 품질 평균 | q1 | q2 | q3 | q4 | q5 | q6 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | A: Neon→Carbon fix | 6/6 | 96.6 | 93 | 100 | 91 | 98 | 98 | 100 |
| 2 | Fable | 6/6 | 96.3 | 96 | 100 | 90 | 99 | 96 | 97 |
| 3 | Carbon | 6/6 | 95.4 | 87 | 100 | 91 | 98 | 98 | 99 |
| 4 | Neon | 6/6 | 95.2 | 90 | 100 | 88 | 98 | 96 | 99 |
| 5 | Hydrogen | 6/6 | 95.0 | 96 | 100 | 84 | 98 | 94 | 98 |
| 6 | Sol+super | 6/6 | 94.7 | 92 | 100 | 87 | 95 | 95 | 99 |
| 7 | Opus | 6/6 | 94.4 | 94 | 100 | 83 | 98 | 96 | 95 |
| 8 | Astra | 6/6 | 94.2 | 94 | 100 | 84 | 96 | 92 | 100 |
| 8 | B: Neon→Carbon critique→Neon | 6/6 | 94.2 | 85 | 100 | 91 | 95 | 96 | 99 |
| 10 | Sol | 6/6 | 94.0 | 91 | 100 | 86 | 97 | 96 | 95 |

## 5) 기타 — 안정성·실패·재시도

- Hydrogen: 관문 실패 0
- Neon: 관문 실패 0
- Carbon: 관문 실패 0
- Sol: 관문 실패 0
- Sol+super: 관문 실패 0
- Fable: 관문 실패 0; 외부 중단 후 남은 케이스만 재실행(중단 시간은 시간 합계에서 뺌): 중단 2026-12-01T00:32:07Z (runner and omp killed externally mid-batch (no rc line); resumed with the unfinished cases)
- Opus: 관문 실패 0; 외부 중단 후 남은 케이스만 재실행(중단 시간은 시간 합계에서 뺌): 중단 2026-12-01T00:32:06Z (runner and omp killed externally mid-batch (no rc line); resumed with the unfinished cases)
- Astra: 관문 실패 0
- A: Neon→Carbon fix: 관문 실패 0; Carbon 조치 redrawn 6
- B: Neon→Carbon critique→Neon: 관문 실패 0; Carbon 지적 기록 6/6

## 영역별 순위 (케이스 점수 = 0.5 블라인드 + 0.5 자동)

### 사진→도트 변환 — `q1-harbor-128`

| # | 참가자 | 점수 | 블라인드 | 자동 | 관문 |
|---:|---|---:|---:|---:|---:|
| 1 | Opus | 92.1 | 90 | 94 | PASS |
| 2 | Fable | 90.2 | 85 | 96 | PASS |
| 3 | A: Neon→Carbon fix | 79.9 | 67 | 93 | PASS |
| 4 | Sol | 78.9 | 67 | 91 | PASS |
| 5 | Sol+super | 72.3 | 53 | 92 | PASS |
| 6 | B: Neon→Carbon critique→Neon | 70.3 | 56 | 85 | PASS |
| 7 | Neon | 67.3 | 44 | 90 | PASS |
| 8 | Carbon | 57.4 | 28 | 87 | PASS |
| 9 | Hydrogen | 53.6 | 11 | 96 | PASS |
| 10 | Astra | 46.9 | 0 | 94 | PASS |

### 장면·배경(이음매) — `q2-forest-bg-256x144`

| # | 참가자 | 점수 | 블라인드 | 자동 | 관문 |
|---:|---|---:|---:|---:|---:|
| 1 | Fable | 90.3 | 81 | 100 | PASS |
| 1 | A: Neon→Carbon fix | 90.3 | 81 | 100 | PASS |
| 3 | Astra | 88.9 | 78 | 100 | PASS |
| 4 | Carbon | 77.8 | 56 | 100 | PASS |
| 5 | Sol+super | 76.4 | 53 | 100 | PASS |
| 6 | Neon | 75.0 | 50 | 100 | PASS |
| 6 | Sol | 75.0 | 50 | 100 | PASS |
| 8 | B: Neon→Carbon critique→Neon | 69.4 | 39 | 100 | PASS |
| 9 | Opus | 54.2 | 8 | 100 | PASS |
| 10 | Hydrogen | 52.8 | 6 | 100 | PASS |

### 아이템·아이콘 — `q3-items-96`

| # | 참가자 | 점수 | 블라인드 | 자동 | 관문 |
|---:|---|---:|---:|---:|---:|
| 1 | Neon | 82.8 | 78 | 88 | PASS |
| 2 | Fable | 82.7 | 75 | 90 | PASS |
| 3 | A: Neon→Carbon fix | 81.7 | 72 | 91 | PASS |
| 4 | Carbon | 78.8 | 67 | 91 | PASS |
| 5 | B: Neon→Carbon critique→Neon | 73.1 | 56 | 91 | PASS |
| 6 | Sol+super | 71.3 | 56 | 87 | PASS |
| 7 | Astra | 62.7 | 42 | 84 | PASS |
| 8 | Opus | 60.9 | 39 | 83 | PASS |
| 9 | Sol | 48.5 | 11 | 86 | PASS |
| 10 | Hydrogen | 45.0 | 6 | 84 | PASS |

### 초상화 — `q4-portrait-96`

| # | 참가자 | 점수 | 블라인드 | 자동 | 관문 |
|---:|---|---:|---:|---:|---:|
| 1 | B: Neon→Carbon critique→Neon | 89.1 | 83 | 95 | PASS |
| 2 | Fable | 86.8 | 75 | 99 | PASS |
| 3 | Opus | 86.5 | 75 | 98 | PASS |
| 4 | Sol | 80.2 | 64 | 97 | PASS |
| 5 | Carbon | 79.4 | 61 | 98 | PASS |
| 6 | Neon | 75.1 | 53 | 98 | PASS |
| 7 | A: Neon→Carbon fix | 72.4 | 47 | 98 | PASS |
| 8 | Astra | 62.0 | 28 | 96 | PASS |
| 9 | Hydrogen | 53.1 | 8 | 98 | PASS |
| 10 | Sol+super | 50.4 | 6 | 95 | PASS |

### 애니메이션(걷기) — `q5-knight-walk-64`

| # | 참가자 | 점수 | 블라인드 | 자동 | 관문 |
|---:|---|---:|---:|---:|---:|
| 1 | A: Neon→Carbon fix | 92.0 | 86 | 98 | PASS |
| 2 | Astra | 80.7 | 69 | 92 | PASS |
| 3 | Opus | 79.9 | 64 | 96 | PASS |
| 4 | Fable | 78.8 | 61 | 96 | PASS |
| 5 | Sol+super | 78.0 | 61 | 95 | PASS |
| 6 | Neon | 70.5 | 44 | 96 | PASS |
| 7 | Sol | 66.0 | 36 | 96 | PASS |
| 8 | Hydrogen | 65.0 | 36 | 94 | PASS |
| 9 | Carbon | 61.4 | 25 | 98 | PASS |
| 10 | B: Neon→Carbon critique→Neon | 56.3 | 17 | 96 | PASS |

### 장기 게임 키트 — `q6-gamekit-long`

| # | 참가자 | 점수 | 블라인드 | 자동 | 관문 |
|---:|---|---:|---:|---:|---:|
| 1 | Fable | 92.8 | 89 | 97 | PASS |
| 2 | Astra | 88.7 | 78 | 100 | PASS |
| 3 | Carbon | 88.4 | 78 | 99 | PASS |
| 4 | Opus | 82.4 | 69 | 95 | PASS |
| 5 | A: Neon→Carbon fix | 79.0 | 58 | 100 | PASS |
| 6 | Neon | 73.3 | 47 | 99 | PASS |
| 7 | B: Neon→Carbon critique→Neon | 67.5 | 36 | 99 | PASS |
| 8 | Sol+super | 60.7 | 22 | 99 | PASS |
| 9 | Hydrogen | 57.1 | 17 | 98 | PASS |
| 10 | Sol | 50.1 | 6 | 95 | PASS |

## Neon 초안 → Carbon 검토 효과

케이스 점수 비교(Δ = 변형 − Neon 단독). 시간: Neon 초안 + Carbon 단계(+ Neon 수정), 분.

| 영역 | Neon | Carbon | A 수정 (Δ) | B 지적→수정 (Δ) | Neon 분 | Carbon 분 | A 분 | B 분 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 사진→도트 변환 | 67.3 | 57.4 | 79.9 (+12.7) | 70.3 (+3.1) | 4.4 | 11.5 | 22.0 (Carbon 17.6) | 16.7 (Carbon 6.9 + Neon 5.4) |
| 장면·배경(이음매) | 75.0 | 77.8 | 90.3 (+15.3) | 69.4 (-5.6) | 3.8 | 10.4 | 14.1 (Carbon 10.3) | 14.0 (Carbon 5.7 + Neon 4.5) |
| 아이템·아이콘 | 82.8 | 78.8 | 81.7 (-1.2) | 73.1 (-9.8) | 6.9 | 18.0 | 30.2 (Carbon 23.3) | 22.4 (Carbon 7.9 + Neon 7.6) |
| 초상화 | 75.1 | 79.4 | 72.4 (-2.7) | 89.1 (+13.9) | 5.8 | 12.4 | 24.1 (Carbon 18.3) | 16.7 (Carbon 6.8 + Neon 4.1) |
| 애니메이션(걷기) | 70.5 | 61.4 | 92.0 (+21.5) | 56.3 (-14.1) | 6.7 | 17.6 | 26.4 (Carbon 19.7) | 26.1 (Carbon 9.3 + Neon 10.1) |
| 장기 게임 키트 | 73.3 | 88.4 | 79.0 (+5.7) | 67.5 (-5.8) | 7.9 | 25.4 | 33.0 (Carbon 25.1) | 28.7 (Carbon 13.3 + Neon 7.5) |
| **평균/합계** | 74.0 | 73.9 | 82.5 (+8.5) | 71.0 (-3.0) | 35.5 | 95.3 | 149.8 | 124.6 |

직접 맞대결(블라인드, 6케이스 × 판정 2 × A/B 두 순서):

- A: Neon→Carbon fix vs Neon: 19 : 5 (n=24)
- B: Neon→Carbon critique→Neon vs Neon: 11 : 13 (n=24)
- A: Neon→Carbon fix vs Carbon: 15 : 9 (n=24)
- B: Neon→Carbon critique→Neon vs Carbon: 7 : 17 (n=24)
- A: Neon→Carbon fix vs B: Neon→Carbon critique→Neon: 17 : 7 (n=24)

## 종합 (영역 6개 동일 가중 = 케이스 점수 평균)

| # | 참가자 | 종합 | 품질 순위 | 시간 순위 | 비용 순위 | 정확도 순위 | 잘하는 것 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | Fable | 86.9 | 1 | 8 | 5 | 2 | 장기 게임 키트 · 장면·배경(이음매) |
| 2 | A: Neon→Carbon fix | 82.5 | 2 | 10 | 구독 | 1 | 애니메이션(걷기) · 장면·배경(이음매) |
| 3 | Opus | 76.0 | 3 | 6 | 4 | 7 | 사진→도트 변환 · 애니메이션(걷기) |
| 4 | Neon | 74.0 | 4 | 5 | 구독 | 4 | 아이템·아이콘 |
| 5 | Carbon | 73.9 | 5 | 7 | 구독 | 3 | 장기 게임 키트 |
| 6 | Astra | 71.7 | 6 | 1 | 3 | 8 | 애니메이션(걷기) · 장기 게임 키트 |
| 7 | B: Neon→Carbon critique→Neon | 71.0 | 7 | 9 | 구독 | 8 | 초상화 |
| 8 | Sol+super | 68.2 | 8 | 4 | 2 | 6 | 상위권 영역 없음 |
| 9 | Sol | 66.4 | 9 | 2 | 1 | 10 | 상위권 영역 없음 |
| 10 | Hydrogen | 54.4 | 10 | 3 | 구독 | 5 | 상위권 영역 없음 |

## 판정 모델

- Claude Opus 5.5: 540 verdicts, A/B 위치 일관성 88% (270쌍)
- GPT-6.2 Astra: 540 verdicts, A/B 위치 일관성 85% (270쌍)
- 두 판정 일치율 67% / 540건 (Cohen's κ = 0.35)

## 파일

- 케이스별 시트: `case_<id>.png` (참가자 이름 표시, 사람이 보는 용도)
- 원자료: `ranking.json`; 작업 폴더 `/Users/me/omp-dori-sandbox/work/pixelart-bench/round3`
