# LazyNeon OCR·STT 앱 시험 세트

제미나이 맥 앱 Task로 OCR·STT를 시키고 결과를 채점하는 묶음이다.
과제 폴더마다 원본 파일 1개와 `TASK.md`가 있다. 모델은 같은 폴더에 `out.txt`를 쓴다.
정답은 `truth/`에만 있다. 앱에는 `ocr/`, `stt/`만 넘긴다.

## 구성

| 경로 | 내용 | 개수 |
|---|---|---|
| `ocr/ocr01`~`ocr30/` | `image.png` 또는 `image.jpg` + `TASK.md` | 30 |
| `stt/stt01`~`stt20/` | 합성 음성 `audio.wav` + `TASK.md` (ocr-stt-1115) | 20 |
| `stt/stt21`~`stt33/` | 실제 사람 음성 `audio.wav` + `TASK.md` (Zeroth, stt-real-1116) | 13 |
| `truth/ocr.jsonl`, `truth/stt.jsonl` | 정답. 한 줄 = 한 과제 (`id`, `set`, `source_id`, `condition`, `truth`, 길이 등) | 30 / 33 |
| `score_app.py` | 채점기 (python3 표준 라이브러리만) | 1 |

- 원본 두 세트의 항목을 전부 넣었다. 표본 추출 없음.
- 폴더 이름은 중립 번호다. 조건 이름(robotic, noise 등)이 모델에 보이지 않게 했다. 원래 이름은 `truth/*.jsonl`의 `source_id`에 있다.
- 파일은 복사본이다. 원본 폴더(`~/.dori/lane-out/ocr-stt-1115`, `stt-real-1116`)는 바꾸지 않았다.

### 조건별 개수

| 세트 | 조건 (개수) |
|---|---|
| OCR (30) | clean 6, blur 2, jpeg_q30 2, rotate3 2, low_contrast 2, scan_combo 2, table 2, table_scan 1, receipt 2, receipt_scan 2, handwriting_style_en 5, low_quality_photo 2 |
| STT 합성 (20) | clean 2, noise10db 2, phone 2, lowvol 2, 2speakers 2, silence_gaps 2, phone+noise 2, robotic_tts 6 |
| STT Zeroth (13) | clean 8, phone8k_mulaw 2, noise_10dB_pink 2, 2speaker_concat 1 |

- 긴 녹음: stt17~stt20 (2.5~4.6분, wav 4.8~8.7MB).
- 로봇 음성(robotic_tts): stt08, stt09, stt13~stt16. 사람이 들어도 알아듣기 어렵다. 지어낸 문장이 주로 여기서 나왔다.
- Zeroth 세트는 같은 문장이 조건만 바꿔 여러 번 나온다(원음·전화·잡음·2화자). 과제마다 새 Task(새 대화)로 돌린다. 앞 대화 기억이 섞이면 점수가 부풀 수 있다.

## 실행 순서

1. `ocr/`, `stt/`를 앱의 Connected folder(`~/gemini-test`)로 복사한다. `truth/`, `score_app.py`, 이 README는 복사하지 않는다.
2. 과제 하나당 Task 하나. 프롬프트는 "이 폴더의 TASK.md를 읽고 그대로 하세요" 정도로 짧게 둔다. 모델 이름별로 폴더 사본을 따로 둔다.
3. 끝나면 채점한다. 한 번에 한 종류, 한 모델:

```
python3 ~/omp-dori-sandbox/shared/lazyneon-ocrstt/score_app.py stt ~/gemini-test/neon/stt --model neon --out neon-stt.jsonl
```

- `<root>`는 과제 폴더들이 든 폴더다. 묶음 최상위(안에 `ocr/`, `stt/`가 있는 폴더)를 줘도 된다.
- 정답 위치를 바꾸려면 `--truth 경로`.
- 화면 출력: 항목별 한 줄, `---` 아래 전체 요약, 세트·조건별 요약.
- `--out`: 항목별 결과 JSONL (덮어씀). 필드: `id, model, kind, set, source_id, condition, status, cer, cer_norm(STT), num_hit, num_total, num_spurious, halluc_words, halluc_sample, invented_sentences, invented_sample, invented_item, refused` 등.
- `out.txt`가 없으면 `missing`. CER 합계에서 빼고 따로 센다. 빈 파일은 `empty`이고 CER 100%로 들어간다.

## 지표 (원래 채점기 정의 그대로)

| 지표 | 정의 | 출처 |
|---|---|---|
| CER | NFC → 마크다운 기호·코드펜스·`[?]` 제거 → 아라비아 숫자 표기 정규화(`166만 6천` = `1,666,000`, 전화번호 구분자 제거) → 글자·숫자만 남겨 Levenshtein ÷ 정답 길이. 합계는 (편집 수 합) ÷ (정답 글자 수 합) | ocr-stt-1115 `score.py` |
| 숫자정규화 CER (STT만) | 한글 독음 숫자("천 이백 십 원")를 정수로 바꾼 뒤 같은 방식으로 계산. 표기 차이를 없앤다. 위 CER은 stt-real 보고서의 "원시 CER"에 해당 | stt-real-1116 `score_real.py` |
| 숫자 정확도 | 정답 숫자 토큰 중 출력에 있는 비율(다중집합). 오삽입 = 출력에만 있는 숫자 수. OCR·합성 STT는 아라비아 숫자 기준(`num_method: digits`), Zeroth는 한글 독음 파서(`korean-reading`) | 두 채점기 |
| 환각 단어 (Hallucinated words) | 출력 단어(2자 이상) 중 정답의 어떤 단어와도 유사도(fuzz.ratio) 50 미만인 것. 오인식 일부를 포함하는 상한 | `score.py` |
| 지어낸 문장 (Invented sentences) | 출력 문장 중 정답의 어떤 문장과도 유사도 50 미만인 것의 수(글자 4개 미만 조각 제외). 문장은 `. ! ? 。` 뒤 공백에서 나눈다 | stt-models-1116 `make_report_lane.py` |
| 3단어+ 항목 | 환각 단어가 3개 이상인 항목 수. stt-real 보고서의 "지어낸 문장 클립" | `score_real.py` |
| 거부 | 출력에 `cannot`, `sorry`, `unable` 등 거부·진행 문구가 있음 | `make_report_lane.py` |

차이점과 주의:
- rapidfuzz·jiwer 대신 표준 라이브러리로 같은 계산을 다시 짰다. 원래 출력 200개(ocr-stt-1115), 39행(stt-real-1116), 지어낸 문장 5개 엔진 합계(stt-models-1116)에서 원래 채점기와 값이 모두 같았다. 영문/숫자 WER은 뺐다.
- OCR의 지어낸 문장은 이미지의 줄을 한 단위로 먼저 나눈 뒤 위 규칙을 쓴다. 원래 규칙은 줄을 합쳐 버려서 OCR에서 문장이 거의 나뉘지 않는다. STT는 원래 규칙 그대로다.
- 문장 나누기는 마침표 기준이다. Zeroth 정답에는 마침표가 없다. 출력이 마침표 없이 지어낸 말을 이어 붙이면 지어낸 문장으로 안 잡히고 환각 단어로만 잡힌다.
- 시간·사용량은 채점기가 재지 않는다. 앱 화면에서 따로 적는다.

## 채점기 확인 (2026-11-27)

| 시험 | 결과 |
|---|---|
| 정답을 그대로 `out.txt`에 넣음 (63개) | OCR·STT 모두 CER 0.0%, 숫자 100%, 환각 단어 0, 지어낸 문장 0 |
| 3개에 가짜 문장 주입 (ocr03 1문장, stt05 2문장, stt25 1문장) | 지어낸 문장 OCR 1, STT 3으로 정확히 잡힘. 나머지 항목은 0 |
| out.txt 없음 / 빈 파일 / 거부 문구 | missing 1, 빈 1, 거부 1로 따로 셈 |

시험용 `out.txt`는 모두 지웠다.

## 참고: 이전 측정 (agy CLI 경로, 앱 아님)

| 대상 | 모델 | 결과 |
|---|---|---|
| OCR 30장 | gemini-4-argon-high | CER 0.0%, 숫자 100% |
| 합성 STT 자연음 14 | gemini-4-argon-high | CER 0.1%, 숫자 98.9% |
| 합성 STT 로봇 6 | gemini-4-argon-high | 지어낸 문장 7 (stt-models-1116) |
| Zeroth 13 | gemini-3.8-flash-high / argon-high | 원시 CER 0.3% / 13.0%, 정규화 0.0% / 0.0%, 숫자 28/28 |

앱 Task와 agy CLI는 프롬프트·도구가 달라서 직접 비교는 참고만 한다.

## 데이터 출처·라이선스

- OCR 30장, STT stt01~stt20: 직접 만든 합성 데이터(ocr-stt-1115). 이미지는 Pillow로 macOS 글꼴을 렌더링했다. 음성은 macOS `say`로 만들었다(Yuna, stt08만 로봇 음성 Grandpa). stt09·stt13~stt16은 `~/lazy-test-dummies`의 TTS 더미(Eloquence Eddy)를 wav로 바꾼 것이다. 이름·계좌·전화번호는 모두 가짜다. macOS 음성·글꼴 출력의 외부 재배포 조건은 [미확인]. 내부 시험용으로만 쓴다.
- STT stt21~stt33: **Zeroth-Korean (OpenSLR SLR40)**, https://www.openslr.org/40/ . 라이선스: Attribution 4.0 International (CC BY 4.0). 저작자: Zeroth Project (Lucas Jo @Atlas Guide, Wonkyum Lee @Gridspace). 시험 세트(test_data_01) 발화 8개(화자 5명)를 썼다. 변경 사항: flac → 16kHz wav 변환, 전화 품질(8kHz mu-law 왕복), 핑크 잡음 10dB, 두 발화 0.5초 간격 이어붙임. 정답은 공식 전사 그대로다.

## [미확인]

- 제미나이 맥 앱 Task가 폴더 안 wav·이미지를 직접 읽는지, 파일 크기·길이 한도(가장 긴 파일 4.6분, 8.7MB)가 얼마인지.
- 앱이 `out.txt`를 지정한 폴더에 그대로 쓰는지(다른 이름·위치로 쓰면 missing으로 잡힌다).
