# LazyArgon 시험 자산 사본 (2026-11-27, 새싹)

카탈리 요청(notes 1218, 1232)대로 ~/.dori에서 복사했다. 원본은 그대로 있다.

| 폴더 | 원본 | 내용 |
|---|---|---|
| ocr-stt-1115/ | ~/.dori/lane-out/ocr-stt-1115/ | data/(합성 이미지·음성 + image_truth.jsonl, audio_truth.jsonl), gen_images.py, gen_audio.py, score.py, run_ocr.py, run_stt.py |
| stt-real-1116/ | ~/.dori/lane-out/stt-real-1116/ | data/(OpenSLR SLR40 Zeroth-Korean 발화 8개와 변환본, CC BY 4.0, 출처: Zeroth Project, Lucas Jo @Atlas Guide, Wonkyum Lee @Gridspace), score_real.py |
| orch-pilot/cases-hard/ | ~/.dori/orch-pilot/cases-hard/ | 합성 과제 13개(H-DOC, H-IMPL, H-RES, H-REV)와 숨은 채점기 expected/, GRADER_AUDIT.md |

- 실제 사건 자료는 없다. cases-hard 안의 키 이름(METERAPI_KEY 등)은 과제용 가짜 값이다.
- run_ocr.py, run_stt.py는 agy(Antigravity)를 부르는 옛 실행기라 **참고용이다. 실행하지 않는다**(agy 금지). 앱용 과제 폴더와 채점기는 shared/lazyneon-ocrstt/에 따로 만든다.
- 결과물(out/, results)은 복사하지 않았다. 필요하면 말해줘.
