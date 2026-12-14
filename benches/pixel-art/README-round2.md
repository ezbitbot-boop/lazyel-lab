# pixelart-bench round 2 — 품질 라운드

라운드 1(24문제, 통과 여부)과 별개로, 문제 수를 줄이고 크게 만들어 **품질**로 순위를 매기는 라운드.
비교 대상: Hydrogen, Neon, Carbon(Gemini 앱 Task 모드, 리드가 수동 투입), Sol, Sol+super, Fable(로컬 실행).
라운드 1 파일은 건드리지 않고 지표 함수(`../scorer.py`)와 기준 변환(`../gen_cases.py`)만 가져다 쓴다.

## 케이스 (6개, 4배치, 배치당 3케이스 이하)

| 배치 | id | 내용 | 출력 | 색 | 투명 |
|---|---|---|---|---|---|
| 1 | `q1-harbor-128` | 합성 항구 사진(512²) → 도트 장면 | `output.png` 128×128 | ≤32 | 불투명 |
| 1 | `q2-forest-bg-256x144` | 횡스크롤 풍경 배경, 가로 이음매 없음 | `background.png` 256×144 | ≤32 | 불투명 |
| 2 | `q3-items-96` | 아이템 4종 세트(투구·물약·슬라임·상자) | `items.png` 4×(96×96) | ≤32 공유 | 투명 |
| 2 | `q4-portrait-96` | 합성 인물 렌더(384², 가상 인물) → 도트 초상화 | `output.png` 96×96 | ≤24 | 불투명 |
| 3 | `q5-knight-walk-64` | 기사 걷기 8프레임 | `sprite_walk.png` 8×(64×64) | ≤32 | 투명 |
| 4 | `q6-gamekit-long` | **장기·다단계**: 공유 팔레트 → 연결 타일 9종(16px autotile) → 32px 주인공 8프레임 → 타일+주인공 조합 장면 160×96 → 코드로 측정한 `selfcheck.json` | 5개 파일 | 팔레트 ≤16 | 혼합 |

입력 이미지 두 장은 `gen_round2.py`가 Pillow/numpy로 그린 합성 이미지(사진·실존 인물 없음, CC0-1.0).
`gen_round2.py`는 결정적이다(다시 돌려도 같은 결과).

## 실행

```bash
cd /Users/me/omp-dori-sandbox/work/pixelart-bench/round2
../.venv/bin/python gen_round2.py                  # cases/, batches/, cases.json (재생성)
../.venv/bin/python -m pytest -q tests             # 채점기 검증
./run_model.sh sol|sol-super|fable [첫배치] [끝배치] # 로컬 모델 실행 → runs/<m>/, logs/<m>/times.jsonl
```

Gemini: `~/Documents/untitled folder/pix2-{hydrogen,neon,carbon}`에 cases/와 batches/를 복사해 두었고, 리드가 폴더마다
배치 N=1..4에 대해 아래 한 줄을 보낸다:

```
이 폴더의 batches/batch-N/TASK.md 를 열어 그대로 수행해. 작업 루트는 이 폴더야. 이 폴더 밖은 읽거나 쓰지 마. 인터넷은 쓰지 마.
```

끝나면 `rsync -a "<pix2-m>/" runs/<m>/`로 가져온 뒤 채점한다. 모델은 케이스마다 `results.jsonl`에
`{"id","done","method","started","finished"}`(UTC ISO)를 남기고, 리드의 전송·완료 시각은 `gemini-send-log.tsv`에 기록한다.

채점·블라인드 판정·보고서:

```bash
../.venv/bin/python score_round2.py runs/*            # 관문 + 자동 품질 → runs/<m>/score2.json
../.venv/bin/python judge_round2.py prepare           # 익명 A/B 비교 이미지 (runs/에 있는 모델 전부)
../.venv/bin/python judge_round2.py run opus          # 판정 1: Claude Opus 5.5 (omp -p --no-tools, 이미지 첨부)
../.venv/bin/python judge_round2.py run astra         # 판정 2: GPT-6.2 Astra (codex exec -i, read-only)
../.venv/bin/python judge_round2.py report            # report/ranking.md, ranking.json, case_<id>.png
```

## 채점

### 1. 관문(하드 제약, 라운드 1과 같은 임계값)
파일 존재·디코드, 정확한 크기(깨끗한 정수배 확대는 lenient로만 인정), 색 수 제한, 최소 색 수, 투명/불투명 규칙,
반투명 픽셀 0개. 종류별 추가 관문:

| 케이스 | 관문 |
|---|---|
| photo | SSIM ≥ 0.5×기준 변환 SSIM, 밝기 상관 ≥ 0.5, 8×8 평균 ΔE ≤ 20 |
| background | 가로 랩 이음매 ΔE ≤ max(1.25×내부 열 경계 p90, 3) |
| itemset | 칸별 테두리 투명 ≥ 0.6, 칸별 커버리지 0.15~0.95, 칸별 최대 연결 성분 ≥ 0.6 |
| sprite | 라운드 1 walk 기준(IoU 평균 ≥ 0.45, 팔레트 overlap ≥ 0.5, 바닥선 ≤ max(2,H/8), 중심 ≤ 0.25W, 서로 다른 프레임 ≥ 4) |
| gamekit | palette.txt 2~16개의 `#RRGGBB`만 / 세 PNG 불투명 픽셀 100% 팔레트 안 / 타일 이음매 24개(시트 안 이웃 12, 반복 6, 시트 랩 6) 각각 ΔE ≤ max(1.5×두 타일 내부 경계 p90, 3) / 서로 다른 타일 ≥ 5, C와 NW가 30% 이상 다름 / 주인공 시트 sprite 관문 / 주인공 프레임이 장면에 그대로 있음(가장 잘 맞는 위치에서 불투명 픽셀 95% 이상 일치), 주인공이 덮지 않은 칸의 90% 이상이 지정 배치 타일과 픽셀 단위 일치 / selfcheck.json의 측정 필드(팔레트 수, 세 크기, all_in_palette, 반투명 수)가 실제와 일치 |

16px 타일 이음매는 비교 기준선이 30개뿐이라 희소한 텍스처에서 잡음이 커서 계수를 1.5로 완화했다(라운드 1은 1.25).

### 2. 자동 품질(0~100)

| 케이스 | 구성(평균) |
|---|---|
| photo | min(1, SSIM/기준 SSIM), 밝기 상관, 1 − ΔE/30 |
| background | 이음매 점수: 이음매가 내부 경계 p90 이하면 1, 그 3배에서 0 |
| itemset | 아이콘 높이 최소/최대, 아이콘 간 팔레트 overlap 평균, 커버리지(0.30~0.75면 1), 단일 오브젝트 비율 |
| sprite | min(1, IoU/0.75), 팔레트 overlap 최소, 1 − 바닥선 이동/한도, 1 − 중심 이동/한도, 루프(8→1 변화량 / 연속 프레임 변화량 중앙값의 비가 1이면 1, 3배·1/3배면 0) |
| gamekit | 타일 이음매 점수 평균, 주인공 일관성(sprite와 같음), 장면 조합(칸 일치율 × 주인공 일치율), selfcheck 정확도(tiles_seamless 포함 7필드) |

자동 품질은 기술적 일관성만 잰다. 그림이 좋은지는 블라인드 판정이 본다.

### 3. 블라인드 쌍대 판정
- 케이스마다 모델 쌍 전부(6모델이면 15쌍)를 4배 nearest 확대해 A/B로 익명화한 비교 이미지를 만든다
  (photo는 입력 원본을 옆에 같이, 스프라이트는 4프레임씩 2줄, 게임 키트는 장면 + 반복 배치한 타일 + 주인공 시트).
- 판정 모델 두 개(Claude Opus 5.5, GPT-6.2 Astra)가 케이스마다 두 세션을 따로 받는다: set1과 A/B를 바꾼 set2.
  모델 이름이 든 매핑(`judge_keys/`)은 판정 모델에게 보이지 않는다. 판정 모델은 도구 없이 첨부 이미지만 보고 JSON으로 답한다.
- 승점: 승 1, 무 0.5. 모델의 케이스별 블라인드 점수 = 승점/경기 수(%), 두 판정 모델 평균.
- 보고: 판정 모델 간 일치율과 Cohen's κ, 판정 모델별 위치 일관성(A/B를 바꿔도 같은 모델을 골랐는지).
- 주의: 판정 모델이 각각 참가 모델과 같은 계열이다(Opus↔Fable, Astra↔Sol). 그래서 두 판정을 따로도 보고한다.

### 4. 순위
케이스 점수 = 0.5×블라인드(%) + 0.5×자동 품질(관문 실패 시 0). 종합 = 케이스 점수 평균.
`report/ranking.md`에 케이스별 순위, 종합 순위, 시간(로컬은 러너 측정, 모두 모델 자기보고 started/finished)과
모델 쌍별 맞대결(head-to-head, `ranking.json`)이 들어간다. `report/case_<id>.png`는 사람이 볼 수 있게
모델 이름을 붙여 모든 모델 결과를 나란히 놓은 시트다.
