"""Build the STT test set: 5 clean corpus clips (copied) + 15 synthetic say clips with degradations.
Ground truth = the text we fed to `say`. Corpus is only read, never written."""
import json, os, random, shutil, subprocess, wave
import numpy as np

L = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(L, "data", "audio")
CORPUS = os.path.expanduser("~/lazy-test-dummies")
SR = 16000
os.makedirs(D, exist_ok=True)
rng = random.Random(20261115)

NAMES = ["김민준", "이서연", "박지호", "최하은", "정도윤", "강수아", "조예준", "윤지우"]
PLACES = ["강남역", "부산 해운대", "대전 시청", "수원역 앞", "인천 송도", "광주 충장로"]
TEMPL = [
    lambda: f"{rng.choice(NAMES)} 씨가 {rng.randint(1,12)}월 {rng.randint(1,28)}일에 {rng.randint(10,999)*1000}원을 이체했습니다.",
    lambda: f"연락처는 010-{rng.randint(1000,9999)}-{rng.randint(1000,9999)}입니다.",
    lambda: f"{rng.choice(PLACES)}에서 오후 {rng.randint(1,11)}시 {rng.randint(1,59)}분에 만나기로 했어요.",
    lambda: f"계약금은 {rng.randint(1,9)}백만 원이고 잔금은 다음 달 {rng.randint(1,28)}일까지 보내겠습니다.",
    lambda: f"그날 저는 집에 있었고 밖에 나간 적이 없습니다.",
    lambda: f"차량 번호는 {rng.randint(10,99)}가 {rng.randint(1000,9999)}이고 흰색 승용차였습니다.",
    lambda: f"영수증에는 {rng.randint(2,40)}개 품목, 합계 {rng.randint(1,99)},{rng.randint(100,999)}원이라고 적혀 있었습니다.",
    lambda: f"{rng.choice(NAMES)} 씨는 메신저로 돈을 돌려 달라고 여러 번 말했습니다.",
    lambda: f"사건 당일은 20{rng.randint(20,26)}년 {rng.randint(1,12)}월 {rng.randint(1,28)}일 금요일이었습니다.",
    lambda: f"제가 받은 금액은 정확히 {rng.randint(1,999)}만 {rng.randint(1,9)}천 원입니다.",
]


def sentences(n):
    return [rng.choice(TEMPL)() for _ in range(n)]


def say(text, voice, out):
    low = voice == "YunaLow"
    raw = out + ".raw.wav" if low else out
    subprocess.run(["say", "-v", "Yuna" if low else voice, "-o", raw, "--file-format=WAVE", f"--data-format=LEI16@{SR}", text], check=True)
    if low:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", f"asetrate={SR}*0.8,aresample={SR},atempo=1.25", out], check=True)
        os.remove(raw)


def read(p):
    with wave.open(p) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768


def write(p, x):
    x = np.clip(x, -1, 1)
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def tts_concat(sents, voices, gap_s: float = 0.4):
    parts = []
    for i, s in enumerate(sents):
        tmp = os.path.join(os.environ.get("TMPDIR", "/tmp"), f"say_{i}.wav")
        say(s, voices[i % len(voices)], tmp)
        parts.append(read(tmp)); parts.append(np.zeros(int(SR * gap_s)))
        os.remove(tmp)
    return np.concatenate(parts)


def add_noise(x, snr_db, seed):
    r = np.random.default_rng(seed)
    n = r.standard_normal(len(x)).astype(np.float32)
    n = np.convolve(n, np.ones(8) / 8, mode="same")
    ps = np.mean(x[np.abs(x) > 1e-3] ** 2)
    pn = np.mean(n ** 2)
    return x + n * np.sqrt(ps / (pn * 10 ** (snr_db / 10)))


def phone(src, dst):
    # 300-3400 Hz band, resample to 8 kHz mu-law (telephone), back to 16 kHz wav for engines
    mid = dst + ".8k.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af", "highpass=f=300,lowpass=f=3400",
                    "-ar", "8000", "-acodec", "pcm_mulaw", mid], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mid, "-ar", str(SR), "-ac", "1", "-acodec", "pcm_s16le", dst], check=True)
    os.remove(mid)


items = []


def add(cid, cond, text_list, x=None, path=None, note=""):
    p = path or os.path.join(D, cid + ".wav")
    if x is not None:
        write(p, x)
    with wave.open(p) as w:
        dur = w.getnframes() / w.getframerate()
    items.append({"id": cid, "kind": "audio", "condition": cond, "file": os.path.relpath(p, L),
                  "truth": " ".join(text_list), "duration_s": round(dur, 1), "note": note})


man = [json.loads(l) for l in open(os.path.join(CORPUS, "manifest.jsonl"))]
clean = [r for r in man if r["trap"] == "clean_audio_tts"][:5]
for r in clean:
    m4a = next(f for f in r["files"] if f.endswith(".m4a"))
    txt = open(os.path.join(CORPUS, next(f for f in r["files"] if f.endswith(".transcript.txt")))).read().strip()
    cp = os.path.join(D, "corpus_" + os.path.basename(m4a))
    shutil.copy2(os.path.join(CORPUS, m4a), cp)
    wav = os.path.join(D, r["id"] + ".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", cp, "-ar", str(SR), "-ac", "1", wav], check=True)
    add(r["id"], "robotic_tts", [txt], path=wav, note="lazy-test-dummies " + r["id"] + " (Eloquence voice Eddy)")

def base(n, voices=("Yuna",), gap: float = 0.4):
    s = sentences(n)
    return s, tts_concat(s, list(voices), gap)

s, x = base(8);                add("s06_clean", "clean", s, x)
s, x = base(60, ("Yuna",));    add("s07_clean_long", "clean", s, x, note="long")
s, x = base(8, ("Grandpa",));  add("s08_robotic_grandpa", "robotic_tts", s, x)
for cid, n, v in [("p09_phone", 8, "Yuna"), ("p10_phone_long", 60, "Yuna")]:
    s, x = base(n, (v,)); tmp = os.path.join(D, cid + ".src.wav"); write(tmp, x)
    add(cid, "phone", s, path=(phone(tmp, os.path.join(D, cid + ".wav")) or os.path.join(D, cid + ".wav")),
        note="long" if "long" in cid else ""); os.remove(tmp)
s, x = base(8, ("Yuna",));     add("n11_noise10", "noise10db", s, add_noise(x, 10, 11))
s, x = base(34, ("Yuna",));    add("n12_noise10_long", "noise10db", s, add_noise(x, 10, 12), note="long")
s, x = base(8, ("Yuna",));     add("l13_lowvol", "lowvol", s, x * 10 ** (-30 / 20))
s, x = base(8, ("Yuna",));     add("l14_lowvol", "lowvol", s, x * 10 ** (-30 / 20))
s, x = base(12, ("Yuna", "YunaLow"));    add("d15_2spk", "2speakers", s, x)
s, x = base(56, ("Yuna", "YunaLow"));   add("d16_2spk_long", "2speakers", s, x, note="long")
s, x = base(6, ("Yuna",), gap=9.0); add("g17_silence_gaps", "silence_gaps", s, x, note="9s gaps")
s, x = base(6, ("Yuna",), gap=9.0); add("g18_silence_gaps_noise", "silence_gaps", s, add_noise(x, 25, 18), note="9s gaps + faint noise floor")
for cid, v in [("x19_phone_noise", "Yuna"), ("x20_phone_noise", "YunaLow")]:
    s, x = base(8, (v,)); tmp = os.path.join(D, cid + ".src.wav"); write(tmp, add_noise(x, 10, int(cid[1:3])))
    phone(tmp, os.path.join(D, cid + ".wav")); os.remove(tmp)
    add(cid, "phone+noise", s, path=os.path.join(D, cid + ".wav"))

with open(os.path.join(L, "data", "audio_truth.jsonl"), "w") as f:
    for it in items:
        f.write(json.dumps(it, ensure_ascii=False) + "\n")
print(len(items), "clips;", sum(i["duration_s"] > 120 for i in items), "over 2 min")
for it in items:
    print(it["id"], it["condition"], it["duration_s"])
