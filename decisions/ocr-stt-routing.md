# OCR / STT routing — tool-first, Hydrogen excluded from digits

**Changed:** OCR stays `tool_first` on Neon; Carbon is the 10-images-per-batch
alternative; Hydrogen is excluded from vertical text and numbers (a rule in
`skills/ulw/references/media-transcription.md`, not a hard `never` list that would
turn `tool_first` into a gate). Korean STT keeps faster-whisper beside any Gemini
transcription; a person checks numbers and names against the audio. The classifier
emits `stt_model` and a test keeps the rule text and the field naming the same
model.

**Date:** 2026-11-16 (measurements), 2026-11-27/29 (routing notes).

**Repo:** LazyNeon `2b13e2a`; STT history from LazyArgon.

**Test that justified it:**

| Test | Result |
|---|---|
| Easy OCR 30 | Neon/Hydrogen/Carbon CER 0.0%, 574/574 numbers — no signal |
| Hard OCR 40 | Neon 0.0% (40/batch), Carbon 0.0% (10/batch), Hydrogen 1.1% + digit additions |
| STT 20 synthetic | natural CER: 3.8 Flash 0.0, Argon high 0.1, Hydrogen high 2.1 |
| STT 13 real (Zeroth) | raw 3.8 Flash 0.3 / Argon 13.0; normalized both 0.0; local whisper 1.2 |

**Evidence:** `benches/ocr-stt/README.md`.

**Limit:** small n, synthetic TTS and one public set; no conversation, overlap or
dialect. The app and `agy` paths are not directly comparable.