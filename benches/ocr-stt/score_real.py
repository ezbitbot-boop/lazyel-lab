
import json, os, re, sys
from rapidfuzz.distance import Levenshtein as Lev
L = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser("~/.dori/lane-out/ocr-stt-1115"))
import score as S
items = [json.loads(l) for l in open(os.path.join(L, "data", "audio_truth.jsonl"))]
MODELS = ["gemini-3.8-flash-high", "gemini-4-argon-high", "faster-whisper"]
DIG = {"일":1,"이":2,"삼":3,"사":4,"오":5,"육":6,"칠":7,"팔":8,"구":9,"공":0,"영":0}
MUL = {"십":10,"백":100,"천":1000}
BIG = {"만":10**4,"억":10**8,"조":10**12}
NC = "".join(DIG) + "".join(MUL) + "".join(BIG)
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
        else: total += ((sec + (num or 0)) or 1) * BIG[t]; sec = 0; num = None
    return total + sec + (num or 0)
def tokenize(text):
    t0 = S.clean(text).replace("퍼센트", " % ")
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
        multi = any(isinstance(t, str) and (t in MUL or t in BIG) for t in toks)
        unit = (nxt in UNITW) or suf in SUF or suf == "일"
        if has_d or len(run) >= 2 or multi or unit:
            val = parse(toks); items_.append(val); out.append(str(val) + suf + rest)
        else: out.extend(rw)
    for i, w in enumerate(ws):
        v = word_val(w)
        if v is None and w in NATIVE and i + 1 < len(ws) and ws[i + 1] == "시": v = ("d", [NATIVE[w]], "", "")
        if v and run and (run[-1][2] or run[-1][3]) and not (v[0] == "d" and False):
            flush(w); run = []; rw = []
        if v and run and v[0] == "d":
            prev = run[-1]
            if not (prev[1][-1] in BIG and not prev[2] and not prev[3]):
                flush(w); run = []; rw = []
        if v: run.append(v); rw.append(w)
        else:
            flush(w); run = []; rw = []; out.append(w)
    flush(None)
    return items_, " ".join(out).replace("%", "")
def hits(t, o):
    pool = list(o); h = 0
    for x in t:
        if x in pool: pool.remove(x); h += 1
    return h, len(pool)
rows = []
for m in MODELS:
    for it in items:
        p = os.path.join(L, "out", m, it["id"] + ".json")
        if not os.path.exists(p): continue
        r = json.load(open(p)); text = r["text"] or ""
        row = {"engine": m, "id": it["id"], "condition": it["condition"], "seconds": r["seconds"], "error": r["error"], "empty": not text.strip()}
        row.update(S.score(it["truth"], text))
        tn, tt = tokenize(it["truth"]); on, ot = tokenize(text)
        row["kr_num_total"] = len(tn); row["kr_num_hit"], row["kr_num_spur"] = hits(tn, on)
        a_, b_ = S.letters(tt), S.letters(ot)
        row["nchars"] = len(a_); row["nedits"] = Lev.distance(a_, b_)
        row["digits_in_output"] = bool(re.search(r"\d", text))
        row["invented"] = row["halluc_words"] >= 3
        row["truth_norm"] = tt; row["out_norm"] = ot
        rows.append(row)
json.dump(rows, open(os.path.join(L, "results.json"), "w"), ensure_ascii=False, indent=1)
def agg(rs):
    ch = sum(r["chars"] for r in rs); ed = sum(r["edits"] for r in rs)
    nc = sum(r["nchars"] for r in rs); ne = sum(r["nedits"] for r in rs)
    nt = sum(r["kr_num_total"] for r in rs); nh = sum(r["kr_num_hit"] for r in rs)
    return dict(n=len(rs), cer_raw=ed / max(1, ch), cer_norm=ne / max(1, nc), num_hit=nh, num_total=nt, num_spur=sum(r["kr_num_spur"] for r in rs),
                hall_words=sum(r["halluc_words"] for r in rs), invented_clips=sum(r["invented"] for r in rs),
                digit_clips=sum(r["digits_in_output"] for r in rs), err=sum(bool(r["error"]) or r["empty"] for r in rs),
                sec=sum(r["seconds"] for r in rs) / max(1, len(rs)))
summ = {}
for m in MODELS:
    rs = [r for r in rows if r["engine"] == m]
    if not rs: continue
    summ[m] = {"ALL": agg(rs), **{c: agg([r for r in rs if r["condition"] == c]) for c in sorted({r["condition"] for r in rs})}}
json.dump(summ, open(os.path.join(L, "summary.json"), "w"), ensure_ascii=False, indent=1)
for m, v in summ.items():
    for c, a in v.items():
        print(m, c, "n=%d nCER %.3f rawCER %.3f num %d/%d spur %d hall %d inv %d dig %d err %d t %.1f" % (a["n"], a["cer_norm"], a["cer_raw"], a["num_hit"], a["num_total"], a["num_spur"], a["hall_words"], a["invented_clips"], a["digit_clips"], a["err"], a["sec"]))
print("--- diffs (normalized) where edits>0")
for r in rows:
    if r["nedits"] > 0: print(r["engine"], r["id"], r["nedits"], "\n  T:", r["truth_norm"], "\n  O:", r["out_norm"])
