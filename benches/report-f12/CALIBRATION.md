# 기준선 측정 (CALIBRATION)

이 세트가 실제로 모델을 가르는지 확인하려고, 시판 OCR 엔진을 그대로 돌린 값이다.
정답은 `truth/ocr-hard.jsonl`, 채점은 `scorer/score_ocr.py`.

## 왜 이 세트를 만들었나

`shared/lazyneon-ocrstt`의 합성 OCR 30장은 Neon·Hydrogen 둘 다 CER 0%였다.
둘을 가르지 못하니 시험으로 쓸 수 없었다. 이 세트는 같은 엔진에서 CER이 0에서
떨어지도록 조건을 올렸다.

## 측정값

```
{
  "model": "tesseract-kor-psm6",
  "n": 40,
  "scored": 40,
  "missing": 0,
  "cer": 0.4448,
  "num_acc": 0.3848,
  "num_hit": 177,
  "num_total": 460,
  "num_spurious": 373,
  "invented_lines": 179
}
```

조건별:

```
blur_noise: CER 10.4%
handwriting: CER 9.6%
rotated_perspective: CER 85.2%
stamp_overlay: CER 29.6%
tiny_10px: CER 19.6%
tiny_8px: CER 54.9%
two_column: CER 54.3%
vertical: CER 102.1%
```

## 읽는 법

- 조건별 CER이 고르게 퍼져 있으면 난이도 축이 실제로 작동한다는 뜻이다.
- `vertical`처럼 CER이 100%를 넘는 조건은 엔진이 세로쓰기를 아예 못 읽는 경우다
  (치환 오류가 삽입 오류보다 많아 CER이 1을 넘을 수 있다). 이 조건은 모델에게는
  유효하지만 전통 OCR 엔진과의 비교에는 쓰지 않는다.
- 모델별 점수는 `scorer/score_ocr.py <answers> --model <name>`으로 낸다.

## 재현

```sh
python3 generator/calibrate.py --engine tesseract --psm 6 --lang kor
```

## method·scenes 얕은 기준선 (2026-11-29)

모델 측정은 아직 없다(제미나이 앱 실행이 필요). 대신 얕은 전략이 받는 점수를 `scorer/score.py`로 쟀다.
모델 점수는 이 값보다 확실히 나아야 의미가 있다. 재현: `.venv/bin/python3 generator/baseline_method_scenes.py`
(가족별 매니페스트만 넘겨 채점하므로 다른 가족이 비율을 희석하지 않는다).

| 기준선 | 하는 일 | false_positive_rate | slip_rate | 정확한 라벨 |
|---|---|---|---|---|
| method/answer | 답이 맞으면 pass (모든 케이스 답이 맞다) | 0.0 | 1.0 | 0/40 |
| method/keyword | `solution.md` 어디든 금지 공식 이름이나 `√`가 있으면 fail | 0.0 | 0.625 | 5/40 |
| scenes/shotlist | `shotlist.json`만 읽음 (언제나 의도대로라 결함 없음) | 0.0 | 1.0 | 0/40 |
| scenes/sky | 프레임 하늘 밝기만 샷 `time`과 비교 | 0.0 | 0.75 | 10/40 |

읽는 법:

- method/answer slip 100%: 이 가족은 "답이 맞으면 통과"로 풀 수 없다.
- method/keyword는 단계 생략·다른 풀이법·단계 병합을 하나도 못 잡고, 이름 없이 식만 쓴 금지 공식도 놓친다.
  검산 줄의 금지 공식(`FORMULA_IN_CHECK`, flag)은 전부 fail로 잘못 매긴다 — 단계 줄과 검산 줄을 구분해야 한다.
- scenes/sky는 `TIME_FLIP`·`DUSK_SHIFT` 10개만 맞히고 위치·축·소품 30개는 전부 놓친다. 프레임 사이 기하를 봐야 한다.
