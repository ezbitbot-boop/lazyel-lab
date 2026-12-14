"""Build the OCR test set with Pillow. Ground truth = the exact text drawn (line order = reading order)."""
import io, json, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

L = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(L, "data", "images")
os.makedirs(D, exist_ok=True)
rng = random.Random(20261116)
SUP = "/System/Library/Fonts/Supplemental/"
F = {
    "sdgothic": "/System/Library/Fonts/AppleSDGothicNeo.ttc",
    "gothic": SUP + "AppleGothic.ttf",
    "myungjo": SUP + "AppleMyungjo.ttf",
    "bradley": SUP + "Bradley Hand Bold.ttf",
    "noteworthy": "/System/Library/Fonts/Noteworthy.ttc",
    "chalkduster": SUP + "Chalkduster.ttf",
    "markerfelt": "/System/Library/Fonts/MarkerFelt.ttc",
    "brush": SUP + "Brush Script.ttf",
}
NAMES = ["김민준", "이서연", "박지호", "최하은", "정도윤", "강수아"]


def para(n):
    t = [
        lambda: f"{rng.choice(NAMES)} 씨는 2026년 {rng.randint(1,12)}월 {rng.randint(1,28)}일 {rng.randint(10,23)}:{rng.randint(10,59)}에 {rng.randint(1,999)},{rng.randint(100,999)}원을 송금했다.",
        lambda: f"연락처 010-{rng.randint(1000,9999)}-{rng.randint(1000,9999)}, 계좌 {rng.randint(100,999)}-{rng.randint(10,99)}-{rng.randint(100000,999999)}",
        lambda: f"Invoice No. INV-{rng.randint(10000,99999)} / Total KRW {rng.randint(1,99)},{rng.randint(100,999)},{rng.randint(100,999)}",
        lambda: f"본 계약은 갑과 을 사이에 체결되며 잔금은 {rng.randint(1,28)}일 이내 지급한다.",
        lambda: f"Meeting at {rng.choice(['Gangnam', 'Seomyeon', 'Songdo'])} station, {rng.randint(1,12)}/{rng.randint(1,28)} {rng.randint(1,11)}:{rng.randint(10,59)} PM",
        lambda: f"차량번호 {rng.randint(10,99)}가 {rng.randint(1000,9999)}, 사고 접수번호 {rng.randint(2026000000,2026999999)}",
    ]
    return [rng.choice(t)() for _ in range(n)]


def render(lines, font, size, width=None, pad=30, spacing=1.5):
    f = ImageFont.truetype(F[font], size)
    w = width or int(max(f.getlength(l) for l in lines) + 2 * pad)
    h = int(len(lines) * size * spacing + 2 * pad)
    im = Image.new("L", (w, h), 255)
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        d.text((pad, pad + i * size * spacing), l, font=f, fill=0)
    return im


def jpeg(im, q):
    b = io.BytesIO(); im.save(b, "JPEG", quality=q); b.seek(0)
    return Image.open(b).convert("L")


def scan(im, blur=0.0, q=None, rot=0.0, contrast=1.0, noise=0.0, seed=0):
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if contrast != 1.0: im = ImageEnhance.Contrast(im).enhance(contrast)
    if rot: im = im.rotate(rot, expand=True, fillcolor=255, resample=Image.Resampling.BICUBIC)
    if noise:
        a = np.asarray(im).astype(np.float32) + np.random.default_rng(seed).normal(0, noise, im.size[::-1])
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    if q: im = jpeg(im, q)
    return im


def photo(im, seed):
    w, h = im.size
    im = im.resize((w // 3, h // 3), Image.Resampling.BILINEAR).resize((w, h), Image.Resampling.BILINEAR)
    a = np.asarray(im).astype(np.float32)
    grad = np.linspace(0.55, 1.0, w)[None, :] * np.linspace(0.8, 1.0, h)[:, None]
    a = a * grad + np.random.default_rng(seed).normal(0, 12, a.shape)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).rotate(-2.0, expand=True, fillcolor=180)
    return jpeg(im.filter(ImageFilter.GaussianBlur(0.8)), 40)


items = []


def add(iid, cond, im, lines, note=""):
    ext = "jpg" if im.mode == "L" and cond in ("jpeg_q30", "scan_combo", "low_quality_photo") else "png"
    p = os.path.join(D, f"{iid}.{ext}")
    im.save(p, quality=95) if ext == "jpg" else im.save(p)
    items.append({"id": iid, "kind": "image", "condition": cond, "file": os.path.relpath(p, L),
                  "truth": "\n".join(lines), "size": list(im.size), "note": note})


for i, (font, size) in enumerate([("sdgothic", 12), ("sdgothic", 16), ("sdgothic", 24), ("sdgothic", 36), ("myungjo", 20), ("gothic", 16)]):
    ls = para(5); add(f"c{i+1:02d}_clean_{font}{size}", f"clean_{size}px", render(ls, font, size), ls)

k = 7
for cond, kw in [("blur", dict(blur=1.6)), ("jpeg_q30", dict(q=30)), ("rotate3", dict(rot=3.0)), ("low_contrast", dict(contrast=0.25)),
                 ("scan_combo", dict(blur=1.0, q=30, rot=3.0, contrast=0.4, noise=8))]:
    for j, size in enumerate([16, 22]):
        ls = para(5)
        add(f"s{k:02d}_{cond}_{size}", cond, scan(render(ls, "sdgothic", size), seed=k, **kw), ls); k += 1


def table(seed_rows):
    hdr = ["일자", "거래처", "금액(원)", "연락처"]
    rows = [[f"2026-{rng.randint(1,12):02d}-{rng.randint(1,28):02d}", rng.choice(NAMES), f"{rng.randint(1,999)},{rng.randint(100,999)}",
             f"010-{rng.randint(1000,9999)}-{rng.randint(1000,9999)}"] for _ in range(seed_rows)]
    f = ImageFont.truetype(F["sdgothic"], 18)
    cw = [130, 100, 120, 160]; rh = 36; pad = 20
    im = Image.new("L", (sum(cw) + 2 * pad, rh * (len(rows) + 1) + 2 * pad), 255); d = ImageDraw.Draw(im)
    for r, row in enumerate([hdr] + rows):
        x = pad
        for c, cell in enumerate(row):
            d.rectangle([x, pad + r * rh, x + cw[c], pad + (r + 1) * rh], outline=0, width=1)
            d.text((x + 8, pad + r * rh + 8), cell, font=f, fill=0); x += cw[c]
    return im, [" ".join(r) for r in [hdr] + rows]


for j, n in enumerate([5, 8, 12]):
    im, ls = table(n)
    if j == 2: im = scan(im, blur=0.8, q=40, rot=2.0, seed=99)
    add(f"t{k:02d}_table{n}", "table" if j < 2 else "table_scan", im, ls); k += 1


def receipt(n):
    items_ = [(rng.choice(["아메리카노", "김밥", "생수 500ml", "라면", "우유 1L", "볼펜", "A4용지", "배터리 AA"]), rng.randint(1, 4), rng.randint(5, 80) * 100) for _ in range(n)]
    tot = sum(q * p for _, q, p in items_)
    ls = ["(주)한빛마트 강남점", f"사업자 {rng.randint(100,999)}-{rng.randint(10,99)}-{rng.randint(10000,99999)}",
          f"2026-{rng.randint(1,12):02d}-{rng.randint(1,28):02d} {rng.randint(10,23)}:{rng.randint(10,59)}:{rng.randint(10,59)}", "-" * 28]
    ls += [f"{nm} x{q} {q*p:,}" for nm, q, p in items_]
    ls += ["-" * 28, f"합계 {tot:,}", f"부가세 {tot//11:,}", f"카드 ****-****-****-{rng.randint(1000,9999)}", f"승인번호 {rng.randint(10000000,99999999)}"]
    return ls


for j in range(4):
    ls = receipt(rng.randint(4, 8)); im = render(ls, "gothic", 15, width=320, pad=18, spacing=1.35)
    cond = "receipt"
    if j >= 2: im = scan(im, blur=0.7, q=35, rot=-3.0 if j == 2 else 2.5, contrast=0.6, seed=j); cond = "receipt_scan"
    add(f"r{k:02d}_{cond}", cond, im, [l for l in ls if set(l) != {"-"}], note="dash separator lines excluded from truth"); k += 1

for font in ["bradley", "noteworthy", "chalkduster", "markerfelt", "brush"]:
    ls = [f"Paid {rng.randint(10,999)},{rng.randint(100,999)} won on {rng.randint(1,12)}/{rng.randint(1,28)}/2026",
          f"Call 010-{rng.randint(1000,9999)}-{rng.randint(1000,9999)} before {rng.randint(1,11)}:{rng.randint(10,59)} pm",
          f"Room {rng.randint(100,999)}, ref #{rng.randint(10000,99999)}"]
    add(f"h{k:02d}_hand_{font}", "handwriting_style_en", render(ls, font, 30), ls, note="no Korean handwriting font installed; English+numbers only"); k += 1

for j in range(2):
    ls = para(4); add(f"p{k:02d}_photo", "low_quality_photo", photo(render(ls, "sdgothic", 22), seed=j), ls); k += 1

with open(os.path.join(L, "data", "image_truth.jsonl"), "w") as f:
    for it in items:
        f.write(json.dumps(it, ensure_ascii=False) + "\n")
print(len(items), "images")
