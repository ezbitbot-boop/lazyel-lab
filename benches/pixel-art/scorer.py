#!/usr/bin/env python3
"""Pixel-art benchmark scorer.

Usage:
    scorer.py <model_dir> [<model_dir> ...] [--cases cases.json]

<model_dir> is a run directory holding the model's outputs, either as
<model_dir>/cases/<id>/<file>.png or <model_dir>/<id>/<file>.png.
Case specs (sizes, palettes, thresholds) and kind-4 input images are always
read from this benchmark checkout (cases.json + cases/<id>/input.png), never
from the model directory.

Writes <model_dir>/score.json (per-case JSON + summary) and
<model_dir>/contact_sheet.png, and prints the summary.
Thresholds live in THRESHOLDS below and are documented in README.md.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
from skimage.color import rgb2lab
from skimage.metrics import structural_similarity

BENCH_DIR = Path(__file__).resolve().parent

THRESHOLDS = {
    # grid / upscale detection: fraction of pixels differing from their k*k block centre
    "grid_nonuniform_max": 0.005,
    # given palette: >= this fraction of opaque pixels must be exact palette colours ...
    "palette_exact_min": 0.99,
    # ... and no opaque pixel may be farther than this CIE76 dE from the nearest palette colour
    "palette_max_de": 5.0,
    # transparency (required): share of per-frame border pixels with alpha == 0
    "border_transparent_min": 0.6,
    # semi-transparent pixels (0 < alpha < 255) allowed when transparency is required
    "semi_transparent_max": 0,
    # minimum distinct opaque colours (non-trivial art)
    "min_colors": {"sprite": 2, "icon": 2, "tile": 2, "photo": 3},
    # opaque-pixel coverage per sprite frame / icon canvas (transparent kinds)
    "sprite_coverage": [0.03, 0.90],
    "icon_coverage": [0.15, 0.95],
    # sprites
    "sprite_iou_mean_min": {"idle": 0.60, "walk": 0.45, "attack": 0.30},
    "sprite_center_drift_max": {"idle": 0.15, "walk": 0.25, "attack": 0.40},  # fraction of frame width
    "sprite_palette_overlap_min": 0.5,  # |Ci & C0| / min(|Ci|, |C0|), worst frame
    "sprite_bottom_drift_px": lambda h: max(2, h // 8),  # ground line, native px
    "sprite_distinct_frames_min": lambda n: max(2, math.ceil(n / 2)),
    "cross_anim_iou_min": 0.30,
    "cross_anim_palette_overlap_min": 0.5,
    # icons: largest 4-connected opaque component share of opaque pixels
    "icon_main_component_min": 0.6,
    # icons with an opaque background: most common colour must not fill the whole canvas
    "icon_bg_share_max": 0.90,
    # tiles: wrap seam mean dE <= max(factor * p90(interior adjacent-line dE), floor)
    "seam_factor": 1.25,
    "seam_floor_de": 3.0,
    # photo conversion
    "photo_preblur_sigma": 1.0,  # native px, applied to both luminance images before SSIM / correlation
    "photo_ssim_ref_factor": 0.5,  # case threshold = factor * SSIM of the reference conversion (cases.json)
    "photo_luma_corr_min": 0.5,
    "photo_color_de_max": 20.0,  # mean dE between 8x8 box thumbnails of output and input
}


# --------------------------------------------------------------------------- helpers

def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def pack_rgb(rgb: np.ndarray) -> np.ndarray:
    rgb = rgb.astype(np.uint32)
    return (rgb[..., 0] << 16) | (rgb[..., 1] << 8) | rgb[..., 2]


def to_lab(rgb: np.ndarray) -> np.ndarray:
    """uint8 RGB array (..., 3) -> CIELAB (..., 3)."""
    flat = rgb.reshape(-1, 1, 3).astype(np.float64) / 255.0
    return rgb2lab(flat).reshape(rgb.shape[:-1] + (3,))


def luminance(rgb: np.ndarray) -> np.ndarray:
    rgb = rgb.astype(np.float64) / 255.0
    return 0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]


def load_rgba(path: Path) -> tuple[np.ndarray, str]:
    with Image.open(path) as im:
        im.load()
        mode = im.mode
        rgba = np.asarray(im.convert("RGBA")).copy()
    return rgba, mode


def check(name: str, value, threshold, ok: bool, lenient: bool | None = None) -> dict:
    c = {"name": name, "value": value, "threshold": threshold, "pass": bool(ok)}
    if lenient is not None:
        c["pass_lenient"] = bool(lenient)
    return c


def rnd(x, n=4):
    return None if x is None else round(float(x), n)


# --------------------------------------------------------------------------- grid

def block_nonuniform(arr: np.ndarray, k: int) -> float:
    """Fraction of pixels whose RGBA differs from the centre pixel of their k*k block."""
    h, w = arr.shape[:2]
    a = arr[: h // k * k, : w // k * k].reshape(h // k, k, w // k, k, arr.shape[2])
    centre = a[:, k // 2, :, k // 2, :]
    diff = np.any(a != centre[:, None, :, None, :], axis=-1)
    return float(diff.mean())


def analyze_grid(arr: np.ndarray, ew: int, eh: int) -> tuple[dict, np.ndarray | None]:
    """Classify the image against the expected native size (ew x eh).

    status: native | clean_upscale | blurry_upscale | wrong_size.
    grid_aligned_frac = share of pixels lying on a uniform k*k grid (1 - nonuniform_frac).
    Returns (info, native_array_or_None). Upscales are downsampled nearest-centre (the
    block-centre pixel of every k*k block), so metrics stay informative even for blurry output.
    """
    h, w = arr.shape[:2]
    tmax = THRESHOLDS["grid_nonuniform_max"]
    if (w, h) == (ew, eh):
        return {"status": "native", "scale": 1, "nonuniform_frac": 0.0, "grid_aligned_frac": 1.0}, arr
    if w % ew == 0 and h % eh == 0 and w // ew == h // eh and w // ew >= 2:
        k = w // ew
        frac = block_nonuniform(arr, k)
        status = "clean_upscale" if frac <= tmax else "blurry_upscale"
        return ({"status": status, "scale": k, "nonuniform_frac": rnd(frac, 5),
                 "grid_aligned_frac": rnd(1 - frac, 5), "downsample": "nearest-centre"},
                arr[k // 2::k, k // 2::k].copy())
    # wrong size: still try to find a native grid for the report
    found = None
    for k in range(min(w, h, 64), 1, -1):
        if w % k == 0 and h % k == 0:
            frac = block_nonuniform(arr, k)
            if frac <= tmax:
                found = (k, frac)
                break
    info = {"status": "wrong_size", "scale": None, "nonuniform_frac": None, "grid_aligned_frac": None}
    if found:
        k, frac = found
        info.update(detected_grid=k, detected_native_size=[w // k, h // k], grid_aligned_frac=rnd(1 - frac, 5))
    return info, None


# --------------------------------------------------------------------------- metrics

def colour_set(rgba: np.ndarray) -> set[int]:
    return set(np.unique(pack_rgb(rgba[rgba[..., 3] == 255][:, :3])).tolist())


def palette_metrics(rgba: np.ndarray, palette_hex: list[str]) -> dict:
    pix = rgba[rgba[..., 3] == 255][:, :3]
    pal = np.array([hex_to_rgb(h) for h in palette_hex], dtype=np.uint8)
    if len(pix) == 0:
        return {"exact_frac": 0.0, "max_de": None}
    packed = pack_rgb(pix)
    in_pal = np.isin(packed, pack_rgb(pal))
    uniq = np.unique(pix[~in_pal], axis=0) if (~in_pal).any() else np.zeros((0, 3), np.uint8)
    max_de = 0.0
    if len(uniq):
        d = np.linalg.norm(to_lab(uniq)[:, None, :] - to_lab(pal)[None, :, :], axis=-1)
        max_de = float(d.min(axis=1).max())
    return {"exact_frac": float(in_pal.mean()), "max_de": max_de}


def border_ring(frame: np.ndarray) -> np.ndarray:
    a = frame[..., 3]
    return np.concatenate([a[0], a[-1], a[1:-1, 0], a[1:-1, -1]])


def bbox(mask: np.ndarray):
    ys, xs = np.nonzero(mask)
    if len(xs) == 0:
        return None
    return [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]


def largest_component_share(mask: np.ndarray) -> float:
    from skimage.measure import label
    lab = label(mask, connectivity=1)
    if lab.max() == 0:
        return 0.0
    counts = np.bincount(lab.ravel())[1:]
    return float(counts.max() / counts.sum())


def split_frames(native: np.ndarray, n: int, w: int) -> list[np.ndarray]:
    return [native[:, i * w:(i + 1) * w] for i in range(n)]


def sprite_metrics(frames: list[np.ndarray]) -> dict:
    n = len(frames)
    masks = [f[..., 3] > 0 for f in frames]
    cover = [float(m.mean()) for m in masks]
    ious = []
    for i in range(n):
        a, b = masks[i], masks[(i + 1) % n]
        if n == 1 or (n == 2 and i == 1):
            continue
        union = (a | b).sum()
        ious.append(float((a & b).sum() / union) if union else 0.0)
    sets = [colour_set(f) for f in frames]
    overlaps = []
    for s in sets[1:]:
        m = min(len(s), len(sets[0]))
        overlaps.append(len(s & sets[0]) / m if m else 0.0)
    boxes = [bbox(m) for m in masks]
    valid = [b for b in boxes if b is not None]
    if len(valid) == n:
        cx = [(b[0] + b[2]) / 2 for b in boxes]
        bottoms = [b[3] for b in boxes]
        center_drift = max(abs(c - cx[0]) for c in cx)
        bottom_drift = max(abs(v - bottoms[0]) for v in bottoms)
        drift = {k: max(abs(b[i] - boxes[0][i]) for b in boxes)
                 for i, k in enumerate(["left", "top", "right", "bottom"])}
    else:
        center_drift = bottom_drift = None
        drift = None
    distinct = len({f.tobytes() for f in frames})
    return {
        "coverage": [rnd(c) for c in cover],
        "iou_consecutive": [rnd(v) for v in ious],
        "iou_mean": rnd(np.mean(ious)) if ious else None,
        "iou_min": rnd(min(ious)) if ious else None,
        "palette_overlap_vs_f0": [rnd(v) for v in overlaps],
        "palette_overlap_min": rnd(min(overlaps)) if overlaps else 1.0,
        "bboxes": boxes,
        "bbox_drift_px": drift,
        "center_drift_px": center_drift,
        "bottom_drift_px": bottom_drift,
        "distinct_frames": distinct,
    }


def seam_metrics(rgb: np.ndarray, axis: str) -> dict:
    """axis 'x': wrap seam between last and first column; 'y': last and first row."""
    lab = to_lab(rgb)
    if axis == "y":
        lab = lab.transpose(1, 0, 2)
    interior = np.linalg.norm(lab[:, 1:] - lab[:, :-1], axis=-1).mean(axis=0)
    seam = float(np.linalg.norm(lab[:, -1] - lab[:, 0], axis=-1).mean())
    p90 = float(np.percentile(interior, 90)) if len(interior) else 0.0
    limit = max(THRESHOLDS["seam_factor"] * p90, THRESHOLDS["seam_floor_de"])
    edge_match = float(np.mean(np.all(rgb.transpose(1, 0, 2)[-1] == rgb.transpose(1, 0, 2)[0], axis=-1))
                       if axis == "y" else np.mean(np.all(rgb[:, -1] == rgb[:, 0], axis=-1)))
    return {"seam_de": rnd(seam, 3), "interior_p90_de": rnd(p90, 3), "limit_de": rnd(limit, 3),
            "edge_exact_match_frac": rnd(edge_match), "pass": seam <= limit}


def _photo_pair(native_rgb: np.ndarray, input_rgb: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Luminance of output and of the BOX-downscaled input at native res, both pre-blurred by
    sigma=1 native px so legitimate dithering / 1px outlines are not punished as lost structure."""
    h, w = native_rgb.shape[:2]
    ref = np.asarray(Image.fromarray(input_rgb).resize((w, h), Image.BOX))
    s = THRESHOLDS["photo_preblur_sigma"]
    return gaussian_filter(luminance(native_rgb), s), gaussian_filter(luminance(ref), s)


def photo_ssim(native_rgb: np.ndarray, input_rgb: np.ndarray) -> float:
    """SSIM (gaussian window sigma 1.5) between output and downscaled input, native res."""
    a, b = _photo_pair(native_rgb, input_rgb)
    return float(structural_similarity(a, b, data_range=1.0, gaussian_weights=True, sigma=1.5,
                                       use_sample_covariance=False))


def photo_luma_corr(native_rgb: np.ndarray, input_rgb: np.ndarray) -> float:
    """Pearson correlation of the same luminance pair. SSIM alone scores flat or dark images
    high against low-contrast inputs; correlation is 0 for a flat image."""
    a, b = _photo_pair(native_rgb, input_rgb)
    a, b = a - a.mean(), b - b.mean()
    d = math.sqrt(float((a * a).sum() * (b * b).sum()))
    return float((a * b).sum() / d) if d > 0 else 0.0


def photo_colour_de(native_rgb: np.ndarray, input_rgb: np.ndarray) -> float:
    a = np.asarray(Image.fromarray(native_rgb).resize((8, 8), Image.BOX))
    b = np.asarray(Image.fromarray(input_rgb).resize((8, 8), Image.BOX))
    return float(np.linalg.norm(to_lab(a) - to_lab(b), axis=-1).mean())


# --------------------------------------------------------------------------- per output

def find_case_dir(model_dir: Path, cid: str) -> Path:
    for cand in (model_dir / "cases" / cid, model_dir / cid):
        if cand.is_dir():
            return cand
    return model_dir / "cases" / cid


def score_output(case: dict, out: dict, case_dir: Path) -> dict:
    kind, w, h = case["kind"], case["w"], case["h"]
    frames = out.get("frames", 1)
    ew, eh = w * frames, h
    path = case_dir / out["file"]
    res = {"file": out["file"], "expected_size": [ew, eh], "checks": [], "metrics": {}}
    checks = res["checks"]
    if not path.is_file():
        res["present"] = False
        checks.append(check("present", False, True, False))
        return res
    res["present"] = True
    try:
        arr, mode = load_rgba(path)
    except Exception as e:  # noqa: BLE001 - any decode failure is a scored failure
        res["decodable"] = False
        res["error"] = f"{type(e).__name__}: {e}"
        checks.append(check("decodable", False, True, False))
        return res
    res["decodable"] = True
    res["mode"] = mode
    res["size"] = [arr.shape[1], arr.shape[0]]
    grid, native = analyze_grid(arr, ew, eh)
    res["grid"] = grid
    status = grid["status"]
    checks.append(check("canvas_size", status, "native", status == "native",
                        lenient=status in ("native", "clean_upscale")))
    if native is None:
        native = arr  # wrong size: colour/alpha metrics on the raw image, shape-based ones skipped
    m = res["metrics"]
    alpha = native[..., 3]
    semi = int(((alpha > 0) & (alpha < 255)).sum())
    cols = colour_set(native)
    m["distinct_colors"] = len(cols)
    m["color_limit"] = case["colors"]
    m["semi_transparent_px"] = semi
    m["alpha_binary_frac"] = rnd(((alpha == 0) | (alpha == 255)).mean(), 5)
    m["transparent_frac"] = rnd((alpha == 0).mean())
    limit = case["colors"]
    checks.append(check("color_limit", len(cols), limit, len(cols) <= limit))
    mincol = THRESHOLDS["min_colors"][kind]
    checks.append(check("min_colors", len(cols), mincol, len(cols) >= mincol))
    if case.get("palette"):
        pm = palette_metrics(native, case["palette"])
        m["palette_exact_frac"] = rnd(pm["exact_frac"])
        m["palette_max_de"] = rnd(pm["max_de"], 2)
        ok = pm["exact_frac"] >= THRESHOLDS["palette_exact_min"] and (
            pm["max_de"] is not None and pm["max_de"] <= THRESHOLDS["palette_max_de"])
        checks.append(check("palette_adherence", [m["palette_exact_frac"], m["palette_max_de"]],
                            [THRESHOLDS["palette_exact_min"], THRESHOLDS["palette_max_de"]], ok))

    shape_ok = native.shape[:2] == (eh, ew)
    frame_list = split_frames(native, frames, w) if shape_ok else [native]

    if case["transparent"]:
        ring = np.concatenate([border_ring(f) for f in frame_list])
        btf = float((ring == 0).mean())
        m["border_transparent_frac"] = rnd(btf)
        checks.append(check("bg_transparent", rnd(btf), THRESHOLDS["border_transparent_min"],
                            btf >= THRESHOLDS["border_transparent_min"]))
        checks.append(check("no_semi_transparent", semi, THRESHOLDS["semi_transparent_max"],
                            semi <= THRESHOLDS["semi_transparent_max"]))
    else:
        n_nonopaque = int((alpha < 255).sum())
        checks.append(check("fully_opaque", n_nonopaque, 0, n_nonopaque == 0))

    if not shape_ok:
        return res

    if kind == "sprite":
        sm = sprite_metrics(frame_list)
        m["sprite"] = sm
        anim = out["anim"]
        cmin, cmax = THRESHOLDS["sprite_coverage"]
        checks.append(check("frames_nonempty", [min(sm["coverage"]), max(sm["coverage"])], [cmin, cmax],
                            min(sm["coverage"]) >= cmin and max(sm["coverage"]) <= cmax))
        dmin = THRESHOLDS["sprite_distinct_frames_min"](frames)
        checks.append(check("animated", sm["distinct_frames"], dmin, sm["distinct_frames"] >= dmin))
        t = THRESHOLDS["sprite_iou_mean_min"][anim]
        checks.append(check("silhouette_iou", sm["iou_mean"], t, sm["iou_mean"] is not None and sm["iou_mean"] >= t))
        t = THRESHOLDS["sprite_palette_overlap_min"]
        checks.append(check("frame_palette_overlap", sm["palette_overlap_min"], t, sm["palette_overlap_min"] >= t))
        tb = THRESHOLDS["sprite_bottom_drift_px"](h)
        tc = THRESHOLDS["sprite_center_drift_max"][anim] * w
        ok_b = sm["bottom_drift_px"] is not None and sm["bottom_drift_px"] <= tb
        ok_c = sm["center_drift_px"] is not None and sm["center_drift_px"] <= tc
        checks.append(check("bbox_bottom_drift", sm["bottom_drift_px"], tb, ok_b))
        checks.append(check("bbox_center_drift", sm["center_drift_px"], rnd(tc, 2), ok_c))
        res["_frames"] = frame_list
    elif kind == "icon":
        if case["transparent"]:
            cov = float((native[..., 3] > 0).mean())
            m["coverage"] = rnd(cov)
            cmin, cmax = THRESHOLDS["icon_coverage"]
            checks.append(check("coverage", rnd(cov), [cmin, cmax], cmin <= cov <= cmax))
            share = largest_component_share(native[..., 3] > 0)
            m["main_component_share"] = rnd(share)
            t = THRESHOLDS["icon_main_component_min"]
            checks.append(check("single_object", rnd(share), t, share >= t))
        else:
            packed = pack_rgb(native[..., :3]).ravel()
            share = float(np.bincount(np.unique(packed, return_inverse=True)[1]).max() / packed.size)
            m["dominant_color_share"] = rnd(share)
            t = THRESHOLDS["icon_bg_share_max"]
            checks.append(check("has_object", rnd(share), t, share <= t))
    elif kind == "tile":
        rgb = native[..., :3]
        for ax in case["seamless"]:
            sm = seam_metrics(rgb, ax)
            m[f"seam_{ax}"] = sm
            checks.append(check(f"seamless_{ax}", sm["seam_de"], sm["limit_de"], sm["pass"]))
    elif kind == "photo":
        inp = np.asarray(Image.open(BENCH_DIR / "cases" / case["id"] / case["input"]).convert("RGB"))
        rgb = native[..., :3]
        s = photo_ssim(rgb, inp)
        m["ssim"] = rnd(s)
        m["ssim_reference"] = case["ssim_reference"]
        t = case["ssim_min"]
        checks.append(check("ssim", rnd(s), t, s >= t))
        r = photo_luma_corr(rgb, inp)
        m["luma_corr"] = rnd(r)
        t = THRESHOLDS["photo_luma_corr_min"]
        checks.append(check("luma_correlation", rnd(r), t, r >= t))
        if case.get("color_check", True):
            de = photo_colour_de(rgb, inp)
            m["color_de_8x8"] = rnd(de, 2)
            t = THRESHOLDS["photo_color_de_max"]
            checks.append(check("color_fidelity", rnd(de, 2), t, de <= t))
    return res


def cross_anim_checks(outputs: list[dict]) -> list[dict]:
    """Multi-sheet sprite cases: first frame of every sheet vs first frame of the first sheet."""
    firsts = [o.get("_frames", [None])[0] for o in outputs]
    if any(f is None for f in firsts) or len(firsts) < 2:
        return []
    base = firsts[0]
    bm, bs = base[..., 3] > 0, colour_set(base)
    ious, ovs = [], []
    for f in firsts[1:]:
        fm, fs = f[..., 3] > 0, colour_set(f)
        union = (bm | fm).sum()
        ious.append(float((bm & fm).sum() / union) if union else 0.0)
        mn = min(len(bs), len(fs))
        ovs.append(len(bs & fs) / mn if mn else 0.0)
    return [
        check("cross_anim_iou", rnd(min(ious)), THRESHOLDS["cross_anim_iou_min"],
              min(ious) >= THRESHOLDS["cross_anim_iou_min"]),
        check("cross_anim_palette_overlap", rnd(min(ovs)), THRESHOLDS["cross_anim_palette_overlap_min"],
              min(ovs) >= THRESHOLDS["cross_anim_palette_overlap_min"]),
    ]


def read_claims(model_dir: Path) -> dict:
    """id -> {"done": bool, "method": "image-gen" | "code" | other | None} from results.jsonl."""
    claims = {}
    files = [model_dir / "results.jsonl", *sorted((model_dir / "batches").glob("*/results.jsonl"))]
    for f in files:
        if not f.is_file():
            continue
        for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(rec, dict) and "id" in rec:
                method = rec.get("method")
                claims[str(rec["id"])] = {"done": bool(rec.get("done")),
                                          "method": str(method) if method is not None else None}
    return claims


def score_case(case: dict, model_dir: Path, claims: dict | None = None) -> dict:
    cdir = find_case_dir(model_dir, case["id"])
    outs = [score_output(case, o, cdir) for o in case["outputs"]]
    cross = cross_anim_checks(outs) if case["kind"] == "sprite" and len(outs) > 1 else []
    all_checks = [c for o in outs for c in o["checks"]] + cross
    failed = sorted({c["name"] for c in all_checks if not c["pass"]})
    failed_len = sorted({c["name"] for c in all_checks if not c.get("pass_lenient", c["pass"])})
    for o in outs:
        o.pop("_frames", None)
    return {
        "id": case["id"], "kind": case["kind"], "batch": case["batch"],
        "pass": not failed, "pass_lenient": not failed_len,
        "failed": failed, "failed_lenient": failed_len,
        "claimed_done": (claims or {}).get(case["id"], {}).get("done"),
        "claimed_method": (claims or {}).get(case["id"], {}).get("method"),
        "outputs": outs, "cross_checks": cross,
    }


def summarize(results: list[dict]) -> dict:
    kinds = sorted({r["kind"] for r in results})
    present = [r for r in results if all(o.get("decodable") for o in r["outputs"])]  # present + decodable
    return {
        "n_cases": len(results),
        "pass": sum(r["pass"] for r in results),
        "pass_lenient": sum(r["pass_lenient"] for r in results),
        "outputs_usable": len(present),
        "claimed_done": sum(1 for r in results if r["claimed_done"]),
        "claimed_but_unusable": [r["id"] for r in results if r["claimed_done"] and r not in present],
        "by_kind": {k: {"n": sum(r["kind"] == k for r in results),
                        "pass": sum(r["pass"] for r in results if r["kind"] == k),
                        "pass_lenient": sum(r["pass_lenient"] for r in results if r["kind"] == k)}
                    for k in kinds},
        "by_batch": {str(b): {"pass": sum(r["pass"] for r in results if r["batch"] == b),
                              "usable": sum(r in present for r in results if r["batch"] == b)}
                     for b in sorted({r["batch"] for r in results})},
        "by_method": {str(meth): {"n": sum(r["claimed_method"] == meth for r in results),
                                  "pass": sum(r["pass"] for r in results if r["claimed_method"] == meth),
                                  "pass_lenient": sum(r["pass_lenient"] for r in results
                                                      if r["claimed_method"] == meth)}
                      for meth in sorted({r["claimed_method"] for r in results}, key=str)},
        "fail_reasons": _count([n for r in results for n in r["failed"]]),
    }


def _count(names):
    out = {}
    for n in names:
        out[n] = out.get(n, 0) + 1
    return dict(sorted(out.items(), key=lambda kv: -kv[1]))


# --------------------------------------------------------------------------- contact sheet

ROW_H = 128
PAD = 8
LABEL_W = 260


def _checker(w: int, h: int, s: int = 8) -> Image.Image:
    yy, xx = np.mgrid[0:h, 0:w]
    v = np.where(((xx // s) + (yy // s)) % 2 == 0, 200, 235).astype(np.uint8)
    return Image.fromarray(np.dstack([v, v, v, np.full_like(v, 255)]), "RGBA")


def _thumb(img: Image.Image, native_h: int) -> Image.Image:
    img = img.convert("RGBA")
    if img.height == native_h and native_h <= ROW_H:  # native: crisp integer zoom
        s = ROW_H // native_h
        img = img.resize((img.width * s, img.height * s), Image.NEAREST)
    else:  # large canvas, upscaled or wrong size: fit to row height
        f = ROW_H / img.height
        img = img.resize((max(1, round(img.width * f)), ROW_H), Image.NEAREST if f >= 1 else Image.BOX)
    bg = _checker(img.width, img.height)
    bg.alpha_composite(img)
    return bg


def contact_sheet(model_dir: Path, cases: list[dict], results: list[dict], out_path: Path) -> None:
    font = ImageFont.load_default(size=13)
    rows = []
    for case, r in zip(cases, results):
        cdir = find_case_dir(model_dir, case["id"])
        tiles = []
        if case["kind"] == "photo":
            inp = Image.open(BENCH_DIR / "cases" / case["id"] / case["input"]).convert("RGBA")
            tiles.append(inp.resize((round(inp.width * ROW_H / inp.height), ROW_H), Image.LANCZOS))
        for o in case["outputs"]:
            p = cdir / o["file"]
            try:
                with Image.open(p) as im:
                    im.load()
                    t = _thumb(im, case["h"])
                if case["kind"] == "tile" and im.size == (case["w"], case["h"]):
                    reps = (2, 1) if case["seamless"] == ["x"] else (2, 2)
                    big = Image.new("RGBA", (case["w"] * reps[0], case["h"] * reps[1]))
                    for i in range(reps[0]):
                        for j in range(reps[1]):
                            big.paste(im.convert("RGBA"), (i * case["w"], j * case["h"]))
                    t2 = big.resize((round(big.width * ROW_H / big.height), ROW_H), Image.NEAREST)
                    tiles.extend([t, t2])
                    continue
                tiles.append(t)
            except Exception:  # noqa: BLE001
                ph = Image.new("RGBA", (ROW_H, ROW_H), (60, 0, 0, 255))
                ImageDraw.Draw(ph).text((8, ROW_H // 2 - 8), "MISSING" if not p.exists() else "BROKEN",
                                        fill=(255, 200, 200, 255), font=font)
                tiles.append(ph)
        rows.append((case, r, tiles))
    width = LABEL_W + max(sum(t.width + PAD for t in tiles) for _, _, tiles in rows) + PAD
    height = len(rows) * (ROW_H + PAD) + PAD + 24
    sheet = Image.new("RGBA", (width, height), (32, 32, 36, 255))
    d = ImageDraw.Draw(sheet)
    d.text((PAD, 4), f"{model_dir.name}", fill=(255, 255, 255, 255), font=font)
    y = 24 + PAD
    for case, r, tiles in rows:
        colour = (90, 220, 110, 255) if r["pass"] else ((240, 200, 80, 255) if r["pass_lenient"] else (240, 90, 90, 255))
        verdict = "PASS" if r["pass"] else ("PASS(lenient)" if r["pass_lenient"] else "FAIL")
        d.text((PAD, y), case["id"], fill=(255, 255, 255, 255), font=font)
        d.text((PAD, y + 18), f"{case['w']}x{case['h']} c<={case['colors']} {verdict}", fill=colour, font=font)
        if r.get("claimed_method"):
            d.text((PAD + 190, y), r["claimed_method"], fill=(160, 200, 255, 255), font=font)
        for i, name in enumerate(r["failed"][:5]):
            d.text((PAD, y + 36 + 16 * i), f"- {name}", fill=(220, 160, 160, 255), font=font)
        x = LABEL_W
        for t in tiles:
            sheet.paste(t, (x, y))
            x += t.width + PAD
        y += ROW_H + PAD
    sheet.convert("RGB").save(out_path)


# --------------------------------------------------------------------------- main

def load_cases(path: Path) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))["cases"]


def score_model(model_dir: Path, cases: list[dict], sheet: bool = True) -> dict:
    claims = read_claims(model_dir)
    results = [score_case(c, model_dir, claims) for c in cases]
    report = {"model_dir": str(model_dir), "thresholds": _jsonable(THRESHOLDS),
              "summary": summarize(results), "cases": results}
    (model_dir / "score.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    if sheet:
        contact_sheet(model_dir, cases, results, model_dir / "contact_sheet.png")
    return report


def _jsonable(d):
    out = {}
    for k, v in d.items():
        if callable(v):
            out[k] = {"sprite_bottom_drift_px": "max(2, H // 8)",
                      "sprite_distinct_frames_min": "max(2, ceil(N / 2))"}.get(k, "fn")
        else:
            out[k] = v
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model_dirs", nargs="+", type=Path)
    ap.add_argument("--cases", type=Path, default=BENCH_DIR / "cases.json")
    ap.add_argument("--no-sheet", action="store_true", help="skip contact_sheet.png")
    args = ap.parse_args(argv)
    cases = load_cases(args.cases)
    for md in args.model_dirs:
        rep = score_model(md, cases, sheet=not args.no_sheet)
        s = rep["summary"]
        print(json.dumps({"model_dir": str(md), **s}, ensure_ascii=False))
        for r in rep["cases"]:
            v = "PASS" if r["pass"] else ("pass~" if r["pass_lenient"] else "FAIL")
            print(f"  {r['id']:<24} {v:<5} {','.join(r['failed'])}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
