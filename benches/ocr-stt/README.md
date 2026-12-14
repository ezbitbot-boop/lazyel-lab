# OCR / STT — synthetic and public-speech sets (2026-11-15/16, 2026-11-27)

Evidence for the `tool_first` routing rule and for keeping a local
faster-whisper pass next to any Gemini transcription.

## Sets

| Set | Content | Count | Provenance |
|---|---|---|---|
| OCR easy (`ocr-stt-1115`) | Pillow-rendered images: clean, blur, JPEG q30, rotate, low contrast, scan, table, receipt, handwriting-style, low-quality photo | 30 | synthetic, macOS fonts |
| STT synthetic (`stt-models-1116`) | macOS `say` + TTS dummy clips: clean, noise 10 dB, phone, low volume, 2 speakers, silence gaps, robotic TTS | 20 | synthetic |
| OCR hard | 40 images with tesseract CER 44.5% | 40 | synthetic (`lazy-dummies-v2/truth/ocr-hard.jsonl`) |
| STT real (`stt-real-1116`) | OpenSLR SLR40 Zeroth-Korean test utterances, 5 speakers, plus phone/noise/2-speaker variants | 13 | **public, CC BY 4.0**, Zeroth Project |
| App set (`lazyneon-ocrstt`) | the same sets repackaged as one folder per task with `TASK.md`; neutral numbering hides the condition | 30 + 33 | synthetic + Zeroth |

Real case data was never used. Fake names, accounts and phone numbers only.

## Graders

- `score.py` — original OCR/synthetic-STT grader (rapidfuzz/jiwer based) in the
  asset copy.
- `score_real.py` — Zeroth set, adds digit normalization (Hangul readings → integer).
- `score_app.py` — app-set grader, standard library only; reproduces the original
  values on 200 OCR outputs, 39 real-STT rows and 5 invented-sentence engines.
  Verified by feeding the truth back (CER 0.0%), injecting 3 fake sentences
  (caught exactly), and checking missing/empty/refusal states.

## Results

### Easy OCR (30) — ceiling

| Model | CER | Numbers | Invented lines |
|---|---:|---:|---:|
| Neon | 0.0% | 574/574 | 0 |
| Hydrogen | 0.0% | 574/574 | 0 |
| Carbon | 0.0% | 574/574 | 0 |

No routing signal.

### Hard OCR (40, R8)

| Model | CER | Numbers | Real misreads | Invented lines | Batch |
|---|---:|---:|---:|---:|---|
| Neon | 0.0% | 458/460 | 0 (two grader-notation splits) | 0 | 40 at once |
| Carbon | 0.0% | 460/460 | 0 | 0 | 10 per batch (only stable size) |
| Hydrogen | 1.1% | 457/460 | 3 (digits added: 11→111 twice, 918396→9918396) | 0 | fastest |

### STT, 20 synthetic clips

| Model | Natural CER | Natural numbers | All-clip CER | Hallucinated words | s/clip |
|---|---:|---:|---:|---:|---:|
| gemini-3.8-flash-high | 0.0% | 100% | 2.2% | 0 | 108 |
| gemini-4-argon-high | 0.1% | 98.9% | 3.8% | 28 | 68 |
| gemini-4-argon-medium | 0.3% | 97.8% | 6.0% | 81 | 31 |
| gemini-4-hydrogen-high | 2.1% | 93.1% | 6.7% | 64 | 36 |
| gemini-4-hydrogen-xhigh | 0.4% | 96.8% | 25.4% | 333 | 232 |

### STT, 13 real clips (Zeroth-Korean)

| Model | Raw CER | Digit-normalized CER | Numbers | Invented sentences | s/clip |
|---|---:|---:|---:|---:|---:|
| gemini-3.8-flash-high | 0.3% | 0.0% | 28/28 | 0 | 95 |
| gemini-4-argon-high | 13.0% | 0.0% | 28/28 | 0 | 93 |
| faster-whisper large-v3-turbo + VAD (local) | 16.8% | 1.2% | 27/28 | 0 | 6.4 |

Baseline engines on the same assets: whisper.cpp CER 23.2% natural voice,
Google web 36.7% (drops numeric sentences), Apple Vision OCR 2.2%, tesseract
12.9%, Claude Sonnet OCR 0.1%.

## What it changed

- OCR stays `tool_first` on Neon; Carbon is the 10-images-per-batch alternative;
  Hydrogen is excluded from vertical text and numbers.
- Korean STT routing keeps faster-whisper beside Gemini. The owner's hypothesis
  that Hydrogen transcribes Korean better was not confirmed.
- `classify-task.mjs` emits `stt_model`; a test keeps the rule text and the field
  naming the same model.

## Limits

- Synthetic TTS and a small public set; no natural conversation, overlap, dialect
  or long recording.
- Robot-TTS and silence clips separate models more than natural speech does.
- App Task mode and `agy` CLI differ in prompt and tools; cross-mode comparison
  is indicative only.

## Files

`README-app-set.md`, `README-assets.md`, `score_app.py`, `score.py`,
`score_real.py`, `gen_images.py`, `gen_audio.py`, `truth-ocr.jsonl`,
`truth-stt.jsonl`, `truth-ocr-hard.jsonl`.