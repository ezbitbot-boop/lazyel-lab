#!/usr/bin/env python3
"""Score Gemini-app OCR/STT outputs (<root>/<item>/out.txt) against truth/<kind>.jsonl.

usage: python3 score_app.py <ocr|stt> <root> --model NAME [--out results.jsonl] [--truth PATH]

Metric code is copied from ~/.dori/lane-out/ocr-stt-1115/score.py (clean, numbers, score),
stt-real-1116/score_real.py (Korean number tokenizer, normalized CER) and
stt-models-1116/make_report_lane.py (invented sentences, refusal regex).
rapidfuzz/jiwer are replaced by stdlib equivalents (Levenshtein.distance, fuzz.ratio); WER is dropped.
"""
import argparse, json, os, re, sys, unicodedata
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))


# ---- stdlib replacements for rapidfuzz (bit-parallel, exact) ----
def _peq(a):
    d = {}
    for i, c in enumerate(a):
        d[c] = d.get(c, 0) | (1 << i)
    return d


def lev_distance(a, b):
    """rapidfuzz.distance.Levenshtein.distance (unit costs), Myers/Hyyro bit-parallel."""
    if not a: return len(b)
    if not b: return len(a)
    m = len(a); mask = (1 << m) - 1; hb = 1 << (m - 1); peq = _peq(a)
    pv, mv, score = mask, 0, m
    for c in b:
        eq = peq.get(c, 0)
        xv = eq | mv
        xh = ((((eq & pv) + pv) & mask) ^ pv) | eq
        ph = (mv | ~(xh | pv)) & mask
        mh = pv & xh
        if ph & hb: score += 1
        elif mh & hb: score -= 1
        ph = ((ph << 1) | 1) & mask
        mh = (mh << 1) & mask
        pv = (mh | ~(xv | ph)) & mask
        mv = ph & xv
    return score


def lcs_len(a, b):
    if not a or not b: return 0
    m = len(a); mask = (1 << m) - 1; peq = _peq(a); v = mask
    for c in b:
        u = v & peq.get(c, 0)
        v = ((v + u) | (v - u)) & mask
    return m - bin(v).count("1")


def fuzz_ratio(a, b):
    """rapidfuzz.fuzz.ratio = normalized Indel similarity * 100."""
    if not a and not b: return 100.0
    return 200.0 * lcs_len(a, b) / (len(a) + len(b))


# ---- from ocr-stt-1115/score.py ----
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


def norm_numbers(s):
    s = PHONE.sub(lambda m: re.sub(r"\D", "", m.group()), s)
    return NUM.sub(lambda m: num_value(m.group().strip()), s)


def score(truth, text):
    t, o = clean(truth), clean(text)
    tl, ol = letters(norm_numbers(t)), letters(norm_numbers(o))
    edits = lev_distance(tl, ol)
    tn, on = numbers(t), numbers(o)
    nh, n_spurious = multiset_hits(tn, on)
    tw = words(t)
    hall = [w for w in words(o) if len(w) >= 2 and max((fuzz_ratio(w, x) for x in tw), default=0) < 50]
    return {"chars": len(tl), "edits": edits, "cer": edits / max(1, len(tl)),
            "num_total": len(tn), "num_hit": nh, "num_spurious": n_spurious,
            "halluc_words": len(hall), "halluc_sample": hall[:8],
            "len_ratio": round(len(ol) / max(1, len(tl)), 2)}


# ---- from stt-real-1116/score_real.py (Korean number reading -> integer) ----
DIG = {"일":1,"이":2,"삼":3,"사":4,"오":5,"육":6,"칠":7,"팔":8,"구":9,"공":0,"영":0}
MUL = {"십":10,"백":100,"천":1000}
KBIG = {"만":10**4,"억":10**8,"조":10**12}
NC = "".join(DIG) + "".join(MUL) + "".join(KBIG)
SUF = ("퍼센트","달러","원","년","월","시","분","명","%")
UNITW = {"년","월","일","시","분","퍼센트","원","명","개","달러","%"}
REST = ("", "으로", "로", "대", "대까지", "대로", "경", "부터", "까지", "가량", "이", "가", "은", "는", "을", "를", "에", "의", "도", "쯤")
NATIVE = {"한":1,"두":2,"세":3,"네":4,"다섯":5,"여섯":6,"일곱":7,"여덟":8,"아홉":9,"열":10}


def word_val(w):
    w = w.replace(",", "")
    m = re.match(r"^(\d+)([만억조]*)(.*)$", w)
    if m: return ("d", [int(m.group(1))] + list(m.group(2)), "", m.group(3))
    for s_ in SUF:
        i = w.find(s_)
        if i > 0 and w[i + len(s_):] in REST and re.fullmatch("[" + NC + "]+", w[:i]):
            return ("k", list(w[:i]), s_, w[i + len(s_):])
    if re.fullmatch("[" + NC + "]+", w): return ("k", list(w), "", "")
    return None


def parse(tokens):
    total = sec = 0; num = None
    for t in tokens:
        if isinstance(t, int): num = t
        elif t in DIG: num = DIG[t] if num is None else num * 10 + DIG[t]
        elif t in MUL: sec += (num if num is not None else 1) * MUL[t]; num = None
        else: total += ((sec + (num or 0)) or 1) * KBIG[t]; sec = 0; num = None
    return total + sec + (num or 0)


def tokenize(text):
    t0 = clean(text).replace("퍼센트", " % ")
    t0 = re.sub(r"([일이삼사오육칠팔구공영])\s*[쩜점]\s*([일이삼사오육칠팔구공영])", lambda m: f"{DIG[m.group(1)]}점{DIG[m.group(2)]}", t0)
    t0 = re.sub(r"(\d)\.(\d)", r"\1점\2", t0)
    ws = re.sub(r"[^\w\s%,]", " ", t0).split()
    out = []; items_ = []; run = []; rw = []
    def flush(nxt):
        if not run: return
        toks = []
        for r_ in run: toks += r_[1]
        suf, rest = run[-1][2], run[-1][3]
        kr = [r_[0] for r_ in run]
        if kr[-1] == "k" and run[-1][1] == ["일"] and not suf and not rest and len(run) >= 2 and run[-2][1][-1] in ("십", "백"):
            toks = toks[:-1]; suf = "일"
        has_d = "d" in kr
        multi = any(isinstance(t, str) and (t in MUL or t in KBIG) for t in toks)
        unit = (nxt in UNITW) or suf in SUF or suf == "일"
        if has_d or len(run) >= 2 or multi or unit:
            val = parse(toks); items_.append(val); out.append(str(val) + suf + rest)
        else: out.extend(rw)
    for i, w in enumerate(ws):
        v = word_val(w)
        if v is None and w in NATIVE and i + 1 < len(ws) and ws[i + 1] == "시": v = ("d", [NATIVE[w]], "", "")
        if v and run and (run[-1][2] or run[-1][3]):
            flush(w); run = []; rw = []
        if v and run and v[0] == "d":
            prev = run[-1]
            if not (prev[1][-1] in KBIG and not prev[2] and not prev[3]):
                flush(w); run = []; rw = []
        if v: run.append(v); rw.append(w)
        else:
            flush(w); run = []; rw = []; out.append(w)
    flush(None)
    return items_, " ".join(out).replace("%", "")


# ---- from stt-models-1116/make_report_lane.py (invented sentences, refusals) ----
REF = re.compile(r"cannot|can't|unable|sorry|running transcription|waiting for|i am not able", re.I)


def sents(s, by_line):
    # STT: original rule (clean() joins lines, split on . ! ? 。). OCR: each image line is a unit, then the same split.
    parts = s.splitlines() if by_line else [s]
    return [x.strip() for p in parts for x in re.split(r"(?<=[.!?。])\s+|\n+", clean(p)) if len(letters(x)) >= 4]


def invented(truth, text, by_line):
    ts = [letters(norm_numbers(x)) for x in sents(truth, by_line)]
    return [o for o in sents(text, by_line) if max((fuzz_ratio(letters(norm_numbers(o)), t) for t in ts), default=0) < 50]


# ---- app scoring ----
def score_item(kind, it, text):
    row = score(it["truth"], text)
    if kind == "stt":
        tn, tt = tokenize(it["truth"]); on, ot = tokenize(text)
        a_, b_ = letters(tt), letters(ot)
        row["nchars"] = len(a_); row["nedits"] = lev_distance(a_, b_); row["cer_norm"] = row["nedits"] / max(1, len(a_))
        if it["set"] == "zeroth-1116":  # truth spells numbers in Korean -> score_real.py number check
            row["num_total"] = len(tn); row["num_hit"], row["num_spurious"] = multiset_hits(tn, on)
            row["num_method"] = "korean-reading"
        else:
            row["num_method"] = "digits"
    inv = invented(it["truth"], text, by_line=(kind == "ocr"))
    row["invented_sentences"] = len(inv); row["invented_sample"] = [x[:80] for x in inv[:5]]
    row["invented_item"] = row["halluc_words"] >= 3  # stt-real-1116 '지어낸 문장 클립'
    row["refused"] = bool(REF.search(text))
    return row


def agg(rows):
    ok = [r for r in rows if r["status"] != "missing"]
    g = {"n": len(rows), "scored": len(ok), "missing": len(rows) - len(ok),
         "empty": sum(r["status"] == "empty" for r in ok), "refused": sum(r.get("refused", False) for r in ok)}
    for k in ("chars", "edits", "nchars", "nedits", "num_total", "num_hit", "num_spurious", "halluc_words", "invented_sentences"):
        g[k] = sum(r.get(k, 0) for r in ok)
    g["invented_items"] = sum(r.get("invented_item", False) for r in ok)
    g["cer"] = g["edits"] / max(1, g["chars"])
    g["cer_norm"] = g["nedits"] / max(1, g["nchars"]) if g["nchars"] else None
    g["num_acc"] = g["num_hit"] / g["num_total"] if g["num_total"] else None
    return g


def fmt(label, g, kind):
    cer = f"CER {g['cer'] * 100:.1f}%" + (f" (숫자정규화 {g['cer_norm'] * 100:.1f}%)" if kind == "stt" and g["cer_norm"] is not None else "")
    num = f"숫자 {g['num_hit']}/{g['num_total']}" + (f" ({g['num_acc'] * 100:.1f}%)" if g["num_acc"] is not None else "")
    return (f"{label}: n {g['scored']}/{g['n']} | {cer} | {num} 오삽입 {g['num_spurious']} | 환각 단어 {g['halluc_words']}"
            f" | 지어낸 문장 {g['invented_sentences']} (3단어+ 항목 {g['invented_items']}) | 빈 {g['empty']} 거부 {g['refused']} | missing {g['missing']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("kind", choices=["ocr", "stt"])
    ap.add_argument("root", help="folder holding the item folders (or the package root that contains ocr/ and stt/)")
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", help="write per-item rows as JSONL (overwrites)")
    ap.add_argument("--truth", help="truth JSONL (default: truth/<kind>.jsonl next to this script)")
    a = ap.parse_args()
    root = a.root
    if os.path.isdir(os.path.join(root, a.kind)) and not os.path.isdir(os.path.join(root, a.kind + "01")):
        root = os.path.join(root, a.kind)
    truth_path = a.truth or os.path.join(HERE, "truth", a.kind + ".jsonl")
    items = [json.loads(l) for l in open(truth_path, encoding="utf-8") if l.strip()]

    rows = []
    for it in items:
        p = os.path.join(root, it["id"], "out.txt")
        base = {"id": it["id"], "model": a.model, "kind": a.kind, "set": it["set"], "source_id": it["source_id"], "condition": it["condition"]}
        if not os.path.isfile(p):
            rows.append({**base, "status": "missing"}); continue
        text = open(p, encoding="utf-8", errors="replace").read()
        rows.append({**base, "status": "ok" if text.strip() else "empty", **score_item(a.kind, it, text)})

    for r in rows:
        if r["status"] == "missing":
            print(f"{r['id']} {r['condition']}: MISSING"); continue
        extra = f" nCER {r['cer_norm'] * 100:.1f}%" if a.kind == "stt" else ""
        print(f"{r['id']} {r['condition']}: CER {r['cer'] * 100:.1f}%{extra} | 숫자 {r['num_hit']}/{r['num_total']} 오삽입 {r['num_spurious']}"
              f" | 환각 단어 {r['halluc_words']} | 지어낸 문장 {r['invented_sentences']}"
              + (f" {r['invented_sample']}" if r["invented_sentences"] else "") + (" | 빈 출력" if r["status"] == "empty" else "")
              + (" | 거부 문구" if r["refused"] else ""))
    print("---")
    print(fmt(f"{a.model} {a.kind} ALL", agg(rows), a.kind))
    groups = defaultdict(list)
    if a.kind == "stt":
        for r in rows:
            groups["set=" + r["set"]].append(r)
            if r["set"] == "synthetic-1115" and r["condition"] != "robotic_tts":
                groups["synthetic-1115 자연음(robotic_tts 제외)"].append(r)
    for r in rows:
        groups["condition=" + r["condition"]].append(r)
    for k, rs in groups.items():
        print(fmt(f"  {k}", agg(rs), a.kind))

    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
