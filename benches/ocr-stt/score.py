import glob, json, os, re, unicodedata
from collections import defaultdict
import jiwer
from rapidfuzz import fuzz
from rapidfuzz.distance import Levenshtein

L = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(L, "out")
STT = ["google", "whisper_cpp", "faster_whisper", "gemini_agy_audio"]
OCR = ["tesseract", "apple_vision", "gemini_agy", "claude_sonnet"]


def clean(s):
    s = unicodedata.normalize("NFC", s)
    s = "\n".join(l for l in s.splitlines() if not l.strip().startswith("```") and not re.fullmatch(r"[\s\-:|=_*]*", l) or not l.strip())
    s = s.replace("[?]", " ").replace("**", "").replace("|", " ")
    s = re.sub(r"^\s*#+\s*", "", s, flags=re.M)
    return re.sub(r"\s+", " ", s).strip()


def letters(s):
    return "".join(c for c in s if unicodedata.category(c)[0] in "LN")


PHONE = re.compile(r"0\d{1,2}[-\s.]?\d{3,4}[-\s.]?\d{4}")
NUM = re.compile(r"\d[\d,]*(?:\s?[십백천만억](?:\s?\d[\d,]*)?)*")
UNIT = {"십": 10, "백": 100, "천": 1000}
BIG = {"만": 10 ** 4, "억": 10 ** 8}


def num_value(tok):
    tok = tok.replace(",", "").replace(" ", "")
    if tok.isdigit():
        return tok
    total = section = 0; num = None
    for part in re.findall(r"\d+|[십백천만억]", tok):
        if part.isdigit():
            num = int(part)
        elif part in UNIT:
            section += (num if num is not None else 1) * UNIT[part]; num = None
        else:
            total += (section + (num or 0) or 1) * BIG[part]; section = 0; num = None
    return str(total + section + (num or 0))


def numbers(s):
    toks = [re.sub(r"\D", "", m) for m in PHONE.findall(s)]
    s = PHONE.sub(" ", s)
    toks += [num_value(m.strip()) for m in NUM.findall(s)]
    return toks


def multiset_hits(truth, out):
    pool = list(out); hit = 0
    for t in truth:
        if t in pool:
            pool.remove(t); hit += 1
    return hit, len(pool)


def words(s):
    return [w for w in re.sub(r"[^\w\s]", " ", s).split() if w]


def ascii_tokens(s):
    return re.findall(r"[A-Za-z0-9]+", s.replace(",", ""))


def norm_numbers(s):
    s = PHONE.sub(lambda m: re.sub(r"\D", "", m.group()), s)
    return NUM.sub(lambda m: num_value(m.group().strip()), s)


def score(truth, text):
    t, o = clean(truth), clean(text)
    tl, ol = letters(norm_numbers(t)), letters(norm_numbers(o))
    edits = Levenshtein.distance(tl, ol)
    tn, on = numbers(t), numbers(o)
    nh, n_spurious = multiset_hits(tn, on)
    tw = words(t)
    hall = [w for w in words(o) if len(w) >= 2 and max((fuzz.ratio(w, x) for x in tw), default=0) < 50]
    ta, oa = ascii_tokens(norm_numbers(t)), ascii_tokens(norm_numbers(o))
    return {"chars": len(tl), "edits": edits, "cer": edits / max(1, len(tl)),
            "num_total": len(tn), "num_hit": nh, "num_spurious": n_spurious,
            "halluc_words": len(hall), "halluc_sample": hall[:8],
            "en_tokens": len(ta), "en_wer": jiwer.wer(" ".join(ta), " ".join(oa) or "_") if ta else None,
            "len_ratio": round(len(ol) / max(1, len(tl)), 2)}


def run():
    rows = []
    for kind, engines in [("audio", STT), ("image", OCR)]:
        items = {json.loads(l)["id"]: json.loads(l) for l in open(os.path.join(L, "data", f"{kind}_truth.jsonl"))}
        for eng in engines:
            for iid, it in items.items():
                p = os.path.join(OUT, eng, iid + ".json")
                if not os.path.exists(p):
                    rows.append({"kind": kind, "engine": eng, "id": iid, "condition": it["condition"], "status": "missing"}); continue
                r = json.load(open(p))
                row = {"kind": kind, "engine": eng, "id": iid, "condition": it["condition"], "status": "error" if r["error"] else "ok",
                       "error": r["error"], "seconds": r["seconds"], "cost": r["cost"], "duration_s": it.get("duration_s")}
                row.update(score(it["truth"], r["text"] or ""))
                rows.append(row)
    with open(os.path.join(L, "results.jsonl"), "w") as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return rows


def agg(rows):
    a = defaultdict(lambda: defaultdict(float))
    for r in rows:
        if r["status"] == "missing": continue
        for key in [(r["kind"], r["engine"], r["condition"]), (r["kind"], r["engine"], "ALL")]:
            g = a[key]
            g["n"] += 1; g["err"] += r["status"] == "error"
            for k in ["chars", "edits", "num_total", "num_hit", "num_spurious", "halluc_words", "seconds"]:
                g[k] += r.get(k) or 0
            if r.get("en_wer") is not None:
                g["en_tok"] += r["en_tokens"]; g["en_err"] += r["en_wer"] * r["en_tokens"]
            if isinstance(r.get("cost"), (int, float)): g["usd"] += r["cost"]
            g["audio_s"] += r.get("duration_s") or 0
    return a


def fmt_table(a, kind, engines, conds):
    hdr = "| 엔진 | 조건 | n | CER | 숫자 정확도 | 숫자 오삽입 | 환각 단어 | 영문/숫자 WER | 평균 시간(s) | 비용 |"
    lines = [hdr, "|" + "---|" * 10]
    for e in engines:
        for c in conds + ["ALL"]:
            g = a.get((kind, e, c))
            if not g: continue
            cer = g["edits"] / max(1, g["chars"]); na = g["num_hit"] / max(1, g["num_total"])
            wer = f'{g["en_err"] / g["en_tok"]:.1%}' if g["en_tok"] else "-"
            cost = f'${g["usd"]:.2f} (API 환산)' if g["usd"] else ("agy 포인트" if "agy" in e else "무료/로컬")
            err = f' (오류 {int(g["err"])})' if g["err"] else ""
            name = f"**{c}**" if c == "ALL" else c
            lines.append(f'| {e} | {name} | {int(g["n"])}{err} | {cer:.1%} | {na:.1%} | {int(g["num_spurious"])} | {int(g["halluc_words"])} | {wer} | {g["seconds"] / g["n"]:.1f} | {cost} |')
    return "\n".join(lines)


if __name__ == "__main__":
    rows = run()
    a = agg(rows)
    ac = sorted({r["condition"] for r in rows if r["kind"] == "audio"})
    ic = sorted({r["condition"] for r in rows if r["kind"] == "image"})
    md = "## STT\n\n" + fmt_table(a, "audio", STT, ac) + "\n\n## OCR\n\n" + fmt_table(a, "image", OCR, ic) + "\n"
    open(os.path.join(L, "tables.md"), "w").write(md)
    summ = {f"{k[0]}|{k[1]}|{k[2]}": dict(v) for k, v in a.items()}
    json.dump(summ, open(os.path.join(L, "summary.json"), "w"), ensure_ascii=False, indent=1)
    from collections import Counter
    print(Counter((r["kind"], r["engine"], r["status"]) for r in rows))
    for k in sorted(a):
        if k[2] == "ALL":
            g = a[k]; print(k, f'CER {g["edits"] / max(1, g["chars"]):.3f} num {g["num_hit"] / max(1, g["num_total"]):.3f} hall {int(g["halluc_words"])} t {g["seconds"] / g["n"]:.1f}')
