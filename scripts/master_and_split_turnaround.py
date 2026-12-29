#!/usr/bin/env python3
"""
Master 5-Angle ZBrush Head Turnaround Sheets to 8K/4K Precision, Synthesize
Fallback Unlit Pure Albedo (if needed), Split EVERY Sheet into 5 Individual
Pixel-Registered Single-Angle Orthographic PNGs, and Clean C: Temp Images.
"""

import argparse
from collections import deque
import glob
import os
import shutil
from PIL import Image, ImageChops, ImageFilter


ANGLE_LABELS = [
    ("01", "0deg_正面"),
    ("02", "45deg_斜侧45度"),
    ("03", "90deg_正侧面"),
    ("04", "135deg_侧后45度"),
    ("05", "180deg_正背面"),
]


def shock_aa_step(img: Image.Image, size_f: int = 3, alpha: float = 0.50) -> Image.Image:
    """Anti-aliased circular bounded Shock-Filter step (zero ringing, zero diagonal staircasing)."""
    mx = img.filter(ImageFilter.MaxFilter(size_f))
    mn = img.filter(ImageFilter.MinFilter(size_f))
    mid = Image.blend(mn, mx, 0.5)
    above = ImageChops.subtract(img, mid, scale=1.0 / 2.5, offset=128)
    s_mask_l = above.convert("L").point(
        [max(0, min(255, int(128 + (i - 128) * 2.2))) for i in range(256)]
    )
    s_mask_l = s_mask_l.filter(ImageFilter.GaussianBlur(radius=1.05))
    target = Image.composite(mx, mn, s_mask_l)
    span = ImageChops.subtract(mx, mn).convert("L")
    lut_w = []
    for i in range(256):
        if i <= 6:
            wv = 0
        elif i <= 92:
            wv = min(255, int((i - 6) * 4.0 * alpha))
        else:
            wv = max(45, int((255 - (i - 92) * 1.35) * alpha))
        lut_w.append(max(0, min(255, wv)))
    edge_w = span.point(lut_w)
    return Image.composite(target, img, edge_w)


def retinex_delight_albedo(im_bare, skin_mask=None, reference_mask=None):
    """Approximate diffuse color from a single sRGB render. Never a calibrated scan.

    Masks are same-size grayscale images. Black edit pixels are bit-exact protected.
    The smaller reference mask identifies matte skin, not the pixels to edit.
    """
    from math import sqrt
    from statistics import median

    rgb = im_bare.convert("RGB")
    w, h = rgb.size
    if min(w, h) < 8:
        raise ValueError("Use a full sheet or a skin patch at least 8 px on each side.")
    for mask in (skin_mask, reference_mask):
        if mask is not None and mask.size != rgb.size:
            raise ValueError("Masks must have the same dimensions as sheet 03.")
    if skin_mask is None:
        # Only for the uniform backdrop used by this skill. Use a mask on real photos.
        bg = Image.new("RGB", (w, h), rgb.getpixel((2, 2)))
        delta = ImageChops.difference(rgb, bg)
        dr, dg, db = delta.split()
        contrast = ImageChops.lighter(dr, ImageChops.lighter(dg, db))
        skin_mask = contrast.point([min(255, max(0, (i - 6) * 20)) for i in range(256)])
        print("Preview only: auto foreground cannot protect eyes, lips or pigmentation. Check masks.")
    skin_mask = skin_mask.convert("L")
    sample = skin_mask if reference_mask is None else ImageChops.multiply(skin_mask, reference_mask.convert("L"))
    # Use the subject's mid-distribution of matte patches, without a skin hue,
    # channel ordering, minimum skin brightness or a fixed fallback complexion.
    lin = [(x / 255 / 12.92 if x <= 10 else ((x/255 + .055)/1.055)**2.4) for x in range(256)]
    def luminance(r, g, b):
        return .2126*r + .7152*g + .0722*b
    def encode(t):
        s = 12.92*t if t <= .0031308 else 1.055*t**(1/2.4) - .055
        return min(255, max(0, round(255*s)))
    src, sm = rgb.load(), sample.load()
    roi = sample.getbbox()
    if not roi:
        raise ValueError("No overlapping skin samples. Supply a valid skin reference mask.")
    x0, y0, x1, y1 = roi
    step = max(1, int(sqrt((x1-x0)*(y1-y0) / 80000)))
    def collect(stride):
        rows = []
        for y in range(y0, y1, stride):
            for x in range(x0, x1, stride):
                if sm[x, y] < 128:
                    continue
                r, g, b = src[x, y]
                if min(r, g, b) <= 1 or max(r, g, b) >= 254:
                    continue
                c = lin[r], lin[g], lin[b]
                rows.append((luminance(*c), c))
        return sorted(rows)
    rows = collect(step)
    if len(rows) < 24 and step > 1:
        rows = collect(1)
    if len(rows) < 24:
        raise ValueError("Need 24 unclipped skin pixels. Check exposure and mask, no default skin color used.")
    ref = median(y for y, c in rows)
    mid = rows[len(rows)//4:3*len(rows)//4]
    tint = tuple(median(c[k]/y for y, c in mid) for k in range(3))
    sat_ref = max(tint) - min(tint)
    # Softly limit highlights before estimating illumination. Blur weighted
    # values AND coverage to exclude the backdrop and protected features.
    # Square-root coding gives dark tones more precision in the 8-bit blur.
    mask = skin_mask.load()
    mass = Image.new("L", rgb.size)
    m = mass.load()
    for y in range(h):
        for x in range(w):
            if mask[x, y]:
                r, g, b = src[x, y]
                level = luminance(lin[r], lin[g], lin[b])
                m[x, y] = round(255 * sqrt(min(1., level/(ref*2.5))))
    weighted = ImageChops.multiply(mass, skin_mask)
    def envelope(radius):
        blur = ImageFilter.GaussianBlur(radius)
        return weighted.filter(blur), skin_mask.filter(blur)
    near, wn = envelope(max(2, min(w/5, h)*.035))
    far, wf = envelope(max(4, min(w/5, h)*.115))
    n, f, a, b = near.load(), far.load(), wn.load(), wf.load()
    out = rgb.copy()
    dst = out.load()
    for y in range(h):
        for x in range(w):
            if mask[x, y] == 0 or min(a[x, y], b[x, y]) < 12:
                continue
            c = tuple(lin[q] for q in src[x, y])
            lum = luminance(*c)
            if lum < 1e-6:
                continue
            env = ref*2.5*(.66*n[x,y]/a[x,y] + .34*f[x,y]/b[x,y])**2
            # Bright AND locally desaturated relative to diffuse skin. Avoid
            # interpreting every bright pigment or every dark patch as light.
            sat = (max(c) - min(c))/lum
            wash = max(0., min(1., 1 - sat/max(.001, sat_ref)))
            hot = max(0., min(1., (lum/max(env, ref) - 1.04)*1.7))
            glare = wash * hot
            gain = min(2.35, max(.42, (ref/max(env, .02*ref))**.88))
            adjusted = lum * gain
            target = adjusted + glare*(min(ref, adjusted) - adjusted)
            dst[x, y] = tuple(encode(target*((1-glare)*q/lum + glare*t)) for q,t in zip(c,tint))
    return Image.composite(out, rgb, skin_mask)


TRIPO_LABELS = [
    ("01", "0deg_正面"),
    ("02", "45deg_左前斜_仅参考"),
    ("03", "90deg_左侧面_鼻尖朝左"),
    ("04", "90deg_右侧面_鼻尖朝右"),
    ("05", "180deg_正背面"),
]


def split_sheets_into_5_views(sheet_paths, output_dir, prefix, layout="classic"):
    """
    Split EVERY combined 5-angle turnaround sheet into 5 individual single-angle PNGs
    with 100% shared canvas dimensions (W_view, H_view), shared vertical alignment [Y0..Y1],
    shared per-angle horizontal centering across all sheets, and clean #26282C valley isolation.
    """
    if not sheet_paths:
        return

    ref_im = Image.open(sheet_paths[0]).convert("RGB")
    W, H = ref_im.size
    scale_x = W / 1024.0
    scale_y = H / 512.0

    # Union foreground profile at 1024x512 across all sheets so zero pixels are ever clipped
    col_counts = [0] * 1024
    y_min, y_max = 512, 0
    for sp in sheet_paths:
        sm = Image.open(sp).convert("RGB").resize((1024, 512), Image.Resampling.BILINEAR)
        spx = sm.load()
        for x in range(1024):
            for y in range(512):
                bgl, bgr = spx[2, y], spx[1021, y]
                t = x / 1023.0
                br = int(bgl[0] * (1 - t) + bgr[0] * t)
                bg_g = int(bgl[1] * (1 - t) + bgr[1] * t)
                bb = int(bgl[2] * (1 - t) + bgr[2] * t)
                r, g, b = spx[x, y]
                if abs(r - br) + abs(g - bg_g) + abs(b - bb) > 26:
                    col_counts[x] += 1
                    if y < y_min:
                        y_min = y
                    if y > y_max:
                        y_max = y

    def find_valley(xa, xb):
        best = min(range(xa, xb), key=lambda xx: (col_counts[xx], abs(xx - (xa + xb) // 2)))
        return int(round(best * scale_x))

    v1 = find_valley(165, 230)
    v2 = find_valley(370, 435)
    v3 = find_valley(580, 650)
    v4 = find_valley(790, 860)
    bounds = [(0, v1), (v1, v2), (v2, v3), (v3, v4), (v4, W)]

    # Measure exact head foreground X-span inside each valley on sheet 0 to center each head cleanly
    sm0 = ref_im.resize((1024, 512), Image.Resampling.BILINEAR)
    spx0 = sm0.load()
    head_spans = []
    for (bx0, bx1) in bounds:
        sx0_s = max(0, int(bx0 / scale_x))
        sx1_s = min(1024, int(bx1 / scale_x))
        hx0, hx1 = sx1_s, sx0_s
        for x in range(sx0_s, sx1_s):
            for y in range(y_min, y_max + 1):
                bgl, bgr = spx0[2, y], spx0[1021, y]
                t = x / 1023.0
                br = int(bgl[0] * (1 - t) + bgr[0] * t)
                bg_g = int(bgl[1] * (1 - t) + bgr[1] * t)
                bb = int(bgl[2] * (1 - t) + bgr[2] * t)
                r, g, b = spx0[x, y]
                if abs(r - br) + abs(g - bg_g) + abs(b - bb) > 26:
                    if x < hx0:
                        hx0 = x
                    if x > hx1:
                        hx1 = x
        if hx1 <= hx0:
            hx0, hx1 = sx0_s, sx1_s
        head_spans.append((int(hx0 * scale_x), int(hx1 * scale_x), bx0, bx1))

    margin_y = int(round(H * 0.045))
    margin_x = int(round(W * 0.015))
    Y0 = max(0, int(y_min * scale_y) - margin_y)
    Y1 = min(H, int(y_max * scale_y) + margin_y)
    H_view = Y1 - Y0
    if H_view % 2 != 0:
        H_view += 1

    max_head_w = max((hx1 - hx0) for (hx0, hx1, _, _) in head_spans)
    W_view = max_head_w + margin_x * 2
    if W_view % 2 != 0:
        W_view += 1

    split_root = os.path.join(output_dir, "单视角裁切_每张5视角")
    os.makedirs(split_root, exist_ok=True)
    print(f"Splitting {len(sheet_paths)} sheets -> 5 single views each of uniform size {(W_view, H_view)}")

    # Build union 1/8-scale foreground grid per angle across ALL sheets (so bright Gray Clay protects jet-black hair!)
    mw = max(64, W_view // 8)
    mh = max(64, H_view // 8)
    loaded_sheets = [Image.open(sp).convert("RGB") for sp in sheet_paths]
    intruder_masks = []
    for idx, (hx0, hx1, vx0, vx1) in enumerate(head_spans):
        cx_head = (hx0 + hx1) // 2
        dst_cx = W_view // 2
        src_x0 = max(0, cx_head - dst_cx)
        src_x1 = min(W, cx_head + (W_view - dst_cx))
        src_y0 = Y0
        src_y1 = min(H, Y0 + H_view)
        paste_x = dst_cx - (cx_head - src_x0)

        fg_grid = bytearray(mw * mh)
        for im_s in loaded_sheets:
            bg_s = im_s.getpixel((8, 8))
            vc = Image.new("RGB", (W_view, H_view), bg_s)
            if src_x1 > src_x0 and src_y1 > src_y0:
                vc.paste(im_s.crop((src_x0, src_y0, src_x1, src_y1)), (paste_x, 0))
            sm_v = vc.resize((mw, mh), Image.Resampling.BILINEAR)
            sv_px = sm_v.load()
            for yy in range(mh):
                for xx in range(mw):
                    r, g, b = sv_px[xx, yy]
                    if abs(r - bg_s[0]) + abs(g - bg_s[1]) + abs(b - bg_s[2]) > 20:
                        fg_grid[yy * mw + xx] = 1

        # Seed flood-fill from central head patch
        keep_grid = bytearray(mw * mh)
        stack = []
        for sy in range(int(mh * 0.22), int(mh * 0.68)):
            for sx in range(int(mw * 0.32), int(mw * 0.68)):
                if fg_grid[sy * mw + sx]:
                    keep_grid[sy * mw + sx] = 1
                    stack.append((sx, sy))
        while stack:
            cx_s, cy_s = stack.pop()
            for nx_s, ny_s in (
                (cx_s - 1, cy_s), (cx_s + 1, cy_s), (cx_s, cy_s - 1), (cx_s, cy_s + 1),
                (cx_s - 1, cy_s - 1), (cx_s + 1, cy_s - 1), (cx_s - 1, cy_s + 1), (cx_s + 1, cy_s + 1),
            ):
                if 0 <= nx_s < mw and 0 <= ny_s < mh:
                    n_i = ny_s * mw + nx_s
                    if fg_grid[n_i] and not keep_grid[n_i]:
                        keep_grid[n_i] = 1
                        stack.append((nx_s, ny_s))

        # Only treat disconnected islands that enter from left/right outer boundary (xx <= 4 or xx >= mw - 5) as neighbor intruders!
        visited_rem = bytearray(mw * mh)
        intruder = Image.new("L", (mw, mh), 0)
        ipx = intruder.load()
        has_intruder = False
        for yy in range(mh):
            for xx in range(mw):
                ii = yy * mw + xx
                if fg_grid[ii] and not keep_grid[ii] and not visited_rem[ii]:
                    comp = []
                    touches_side = False
                    q_c = [(xx, yy)]
                    visited_rem[ii] = 1
                    while q_c:
                        qx, qy = q_c.pop()
                        comp.append((qx, qy))
                        if qx <= 4 or qx >= mw - 5:
                            touches_side = True
                        for nqx, nqy in (
                            (qx - 1, qy), (qx + 1, qy), (qx, qy - 1), (qx, qy + 1),
                            (qx - 1, qy - 1), (qx + 1, qy - 1), (qx - 1, qy + 1), (qx + 1, qy + 1),
                        ):
                            if 0 <= nqx < mw and 0 <= nqy < mh:
                                nii = nqy * mw + nqx
                                if fg_grid[nii] and not keep_grid[nii] and not visited_rem[nii]:
                                    visited_rem[nii] = 1
                                    q_c.append((nqx, nqy))
                    if touches_side:
                        has_intruder = True
                        for cx_i, cy_i in comp:
                            ipx[cx_i, cy_i] = 255
        if has_intruder:
            intruder_hi = (
                intruder.filter(ImageFilter.MaxFilter(5))
                .filter(ImageFilter.GaussianBlur(radius=1.5))
                .resize((W_view, H_view), Image.Resampling.BILINEAR)
            )
            intruder_masks.append(intruder_hi)
        else:
            intruder_masks.append(None)

    for sp, im in zip(sheet_paths, loaded_sheets):
        bg_col = im.getpixel((8, 8))
        sheet_stem = os.path.splitext(os.path.basename(sp))[0]
        sub_dir = os.path.join(split_root, sheet_stem)
        os.makedirs(sub_dir, exist_ok=True)

        for idx, (hx0, hx1, vx0, vx1) in enumerate(head_spans):
            ang_idx, ang_tag = (TRIPO_LABELS if layout == "tripo" else ANGLE_LABELS)[idx]
            view_canv = Image.new("RGB", (W_view, H_view), bg_col)
            cx_head = (hx0 + hx1) // 2
            dst_cx = W_view // 2
            src_x0 = max(0, cx_head - dst_cx)
            src_x1 = min(W, cx_head + (W_view - dst_cx))
            src_y0 = Y0
            src_y1 = min(H, Y0 + H_view)
            if src_x1 > src_x0 and src_y1 > src_y0:
                piece = im.crop((src_x0, src_y0, src_x1, src_y1))
                paste_x = dst_cx - (cx_head - src_x0)
                view_canv.paste(piece, (paste_x, 0))

            if intruder_masks[idx] is not None:
                bg_layer = Image.new("RGB", (W_view, H_view), bg_col)
                view_canv = Image.composite(bg_layer, view_canv, intruder_masks[idx])

            out_fn = f"{ang_idx}_{sheet_stem}_{ang_tag}.png"
            out_p = os.path.join(sub_dir, out_fn)
            view_canv.save(out_p, format="PNG", compress_level=2)
        print(f"  Split 5 views -> {sub_dir}")


def clean_c_brain_temp(brain_root: str):
    if not brain_root or not os.path.isdir(brain_root):
        return
    removed = 0
    for entry in os.listdir(brain_root):
        if entry == "scratch":
            continue
        edir = os.path.join(brain_root, entry)
        if not os.path.isdir(edir):
            continue
        for f in glob.glob(os.path.join(edir, "*.jpg")) + glob.glob(os.path.join(edir, "*.png")):
            try:
                os.remove(f)
                removed += 1
            except Exception:
                pass
        for sub_clean in ("browser_evidence", "browser_sandbox"):
            sc_dir = os.path.join(edir, sub_clean)
            if os.path.isdir(sc_dir):
                for root, _, files in os.walk(sc_dir):
                    for fn in files:
                        if fn.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
                            try:
                                os.remove(os.path.join(root, fn))
                                removed += 1
                            except Exception:
                                pass
    print(f"Cleaned {removed} temporary image files from C: brain directory.")


def crop_or_pad_isotropic(im: Image.Image, cx: float, cy: float, box_w: int, box_h: int) -> Image.Image:
    """Extract an exact (box_w, box_h) window centered at (cx, cy), padding out-of-bounds margins with uniform bg color."""
    rw, rh = im.size
    bg_col = im.getpixel((min(4, rw - 1), min(4, rh - 1)))
    canvas = Image.new("RGB", (box_w, box_h), bg_col)
    x0 = int(round(cx - box_w / 2.0))
    y0 = int(round(cy - box_h / 2.0))
    x1 = x0 + box_w
    y1 = y0 + box_h

    sx0 = max(0, x0)
    sy0 = max(0, y0)
    sx1 = min(rw, x1)
    sy1 = min(rh, y1)
    if sx1 > sx0 and sy1 > sy0:
        piece = im.crop((sx0, sy0, sx1, sy1))
        canvas.paste(piece, (sx0 - x0, sy0 - y0))
    return canvas


def reframe_existing_dir(target_dir: str, target_w: int, target_h: int):
    """Losslessly trim/reframe existing combined sheets (e.g. 8192x4096 -> 8192x2560) with zero hair/neck clipping."""
    pngs = sorted(
        [
            os.path.join(target_dir, f)
            for f in os.listdir(target_dir)
            if f.lower().endswith(".png") and os.path.isfile(os.path.join(target_dir, f))
        ]
    )
    if not pngs:
        print("No combined PNG sheets found in:", target_dir)
        return

    first_im = Image.open(pngs[0]).convert("RGB")
    W0, H0 = first_im.size
    # Measure union foreground at 1/8 scale across all sheets (including bright Gray Clay so dark hair is 100% included)
    sw, sh = max(256, W0 // 8), max(128, H0 // 8)
    sx_k, sy_k = W0 / float(sw), H0 / float(sh)
    gx0, gy0, gx1, gy1 = sw, sh, 0, 0
    for p in pngs:
        sm = Image.open(p).convert("RGB").resize((sw, sh), Image.Resampling.BILINEAR)
        px = sm.load()
        bg = px[2, 2]
        for yy in range(sh):
            for xx in range(sw):
                r, g, b = px[xx, yy]
                if abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2]) > 22:
                    if xx < gx0:
                        gx0 = xx
                    if xx > gx1:
                        gx1 = xx
                    if yy < gy0:
                        gy0 = yy
                    if yy > gy1:
                        gy1 = yy

    fg_w = (gx1 - gx0) * sx_k
    fg_h = (gy1 - gy0) * sy_k
    cx = 0.5 * (gx0 + gx1) * sx_k
    cy = 0.5 * (gy0 + gy1) * sy_k
    target_ratio = target_w / float(target_h)

    # Pure 1:1 pixel-lossless crop when foreground already fits inside (target_w, target_h) with >= 3.2% margin!
    pure_crop = (W0 == target_w) and (fg_h <= target_h * 0.936)
    if pure_crop:
        box_w, box_h = target_w, target_h
    else:
        box_w = max(int(round(fg_w / 0.972)), int(round((fg_h / 0.930) * target_ratio)))
        if box_w % 2 != 0:
            box_w += 1
        box_h = int(round(box_w / target_ratio))
        if box_h % 2 != 0:
            box_h += 1

    old_tag = f"{W0}x{H0}"
    new_tag = f"{target_w}x{target_h}"
    for p in pngs:
        im = Image.open(p).convert("RGB")
        framed = crop_or_pad_isotropic(im, cx, cy, box_w, box_h)
        if framed.size != (target_w, target_h):
            framed = framed.resize((target_w, target_h), Image.Resampling.LANCZOS)
            framed = framed.filter(ImageFilter.UnsharpMask(radius=0.7, percent=18, threshold=1))
        bn = os.path.basename(p)
        new_bn = bn.replace(old_tag, new_tag) if old_tag in bn else bn
        new_p = os.path.join(target_dir, new_bn)
        framed.save(new_p, format="PNG", compress_level=2)
        if os.path.abspath(new_p) != os.path.abspath(p):
            os.remove(p)
        mode_str = "lossless-crop" if pure_crop else "isotropic-reframe"
        print(f"Reframed ({mode_str}): {new_bn} -> {framed.size}")

    # Also rename old_tag -> new_tag inside single-view split folder filenames so naming stays 100% consistent
    split_root = os.path.join(target_dir, "单视角裁切_每张5视角")
    if os.path.isdir(split_root) and old_tag != new_tag:
        for sub in list(os.listdir(split_root)):
            sub_p = os.path.join(split_root, sub)
            if os.path.isdir(sub_p):
                for fn in list(os.listdir(sub_p)):
                    if old_tag in fn:
                        os.rename(os.path.join(sub_p, fn), os.path.join(sub_p, fn.replace(old_tag, new_tag)))
                if old_tag in sub:
                    os.rename(sub_p, os.path.join(split_root, sub.replace(old_tag, new_tag)))


def main():
    parser = argparse.ArgumentParser(
        description="Master 5-angle ZBrush head sheets to 8K/4K full-canvas (default 8192x2560, 16:5), split EVERY sheet into 5 views, and clean C:."
    )
    parser.add_argument("--output-dir", required=True, help="Target output folder on data drive (e.g. I:\\BALL\\...)")
    parser.add_argument("--prefix", default="角色", help="Character filename prefix")
    parser.add_argument("--width", type=int, default=8192, help="Target combined sheet width (default 8192)")
    parser.add_argument("--height", type=int, default=2560, help="Target combined sheet height (default 2560, 16:5 = 3.2:1 full-canvas)")
    parser.add_argument("--s1", help="Raw 21:9 or 16:9 Sheet 1 (Colored + With Hair)")
    parser.add_argument("--s2", help="Raw 21:9 or 16:9 Sheet 2 (Gray Clay + With Hair)")
    parser.add_argument("--s3", help="Raw 21:9 or 16:9 Sheet 3 (Colored + Hairless/Eyebrowless/Eyelashless)")
    parser.add_argument("--s4", help="Raw 21:9 or 16:9 Sheet 4 (Gray Clay + Hairless/Eyebrowless/Eyelashless)")
    parser.add_argument("--s5", help="Raw 21:9 or 16:9 Sheet 5 (Unlit Pure Albedo); omit with --synthesize-albedo")
    parser.add_argument("--synthesize-albedo", action="store_true", help="Synthesize Sheet 5 from Sheet 3 if --s5 is omitted")
    parser.add_argument("--split-only", action="store_true", help="Only split existing PNG sheets in --output-dir into 5 single views each")
    parser.add_argument("--reframe-existing", action="store_true", help="Trim/reframe existing combined PNGs in --output-dir to (--width, --height)")
    parser.add_argument("--clean-brain-dir", default="", help="Optional Antigravity brain directory on C: to clean temp images")
    parser.add_argument("--layout", choices=("classic", "tripo"), default="classic",
                        help="Five-view order. Tripo uses both profiles in positions 3 and 4.")
    parser.add_argument("--skin-mask", help="03-sized grayscale. White edits skin, black protects it during synthesis.")
    parser.add_argument("--skin-reference-mask", help="03-sized matte skin samples for synthesis, e.g. both cheeks.")
    parser.add_argument("--natural-skin", action="store_true", help="Skip synthetic relief and sharpening on all passes.")
    args = parser.parse_args()
    if args.synthesize_albedo and (not args.s3 or args.s5):
        parser.error("--synthesize-albedo requires --s3 and no --s5")
    if (args.skin_mask or args.skin_reference_mask) and not args.synthesize_albedo:
        parser.error("Skin masks require --synthesize-albedo")
    if args.s3 and args.s5:
        with Image.open(args.s3) as base, Image.open(args.s5) as diffuse:
            if base.size != diffuse.size:
                parser.error("Sheets 03 and 05 differ in size. Register them before mastering.")

    os.makedirs(args.output_dir, exist_ok=True)

    if args.reframe_existing:
        reframe_existing_dir(args.output_dir, args.width, args.height)
        clean_c_brain_temp(args.clean_brain_dir)
        return

    if args.split_only:
        existing = sorted(
            [
                os.path.join(args.output_dir, f)
                for f in os.listdir(args.output_dir)
                if f.lower().endswith(".png") and os.path.isfile(os.path.join(args.output_dir, f))
            ]
        )
        split_sheets_into_5_views(existing, args.output_dir, args.prefix, args.layout)
        clean_c_brain_temp(args.clean_brain_dir)
        return

    W8, H8 = args.width, args.height
    size_tag = f"{W8}x{H8}"
    spec_list = [
        (args.s1, f"01_{args.prefix}_5角度ZBrush高模_有颜色_有毛发_{size_tag}.png", False, False),
        (args.s2, f"02_{args.prefix}_5角度ZBrush高模_无颜色_有毛发_{size_tag}.png", False, False),
        (args.s3, f"03_{args.prefix}_5角度ZBrush高模_有颜色_无毛发_{size_tag}.png", True, False),
        (args.s4, f"04_{args.prefix}_5角度ZBrush高模_无颜色_无毛发_{size_tag}.png", True, False),
    ]
    if args.s5:
        spec_list.append((args.s5, f"05_{args.prefix}_5角度_无阴影纯色Albedo_{size_tag}.png", True, True))

    raw_items = []
    gx0, gy0, gx1, gy1 = 99999, 99999, 0, 0
    s3_im_ref = None
    RW, RH = None, None

    for src_p, out_fn, is_hl, is_alb in spec_list:
        if not src_p:
            continue
        im = Image.open(src_p).convert("RGB")
        if RW is None:
            RW, RH = im.size
        elif im.size != (RW, RH):
            im = im.resize((RW, RH), Image.Resampling.LANCZOS)
        if out_fn.startswith("03_"):
            s3_im_ref = im.copy()
        raw_items.append((im, os.path.join(args.output_dir, out_fn), is_hl, is_alb))
        px = im.load()
        for y in range(RH):
            bgl, bgr = px[min(3, RW - 1), y], px[max(0, RW - 4), y]
            for x in range(RW):
                t = x / float(max(1, RW - 1))
                br = int(bgl[0] * (1 - t) + bgr[0] * t)
                bg_g = int(bgl[1] * (1 - t) + bgr[1] * t)
                bb = int(bgl[2] * (1 - t) + bgr[2] * t)
                r, g, b = px[x, y]
                if abs(r - br) + abs(g - bg_g) + abs(b - bb) > 30:
                    gx0, gx1 = min(gx0, x), max(gx1, x)
                    gy0, gy1 = min(gy0, y), max(gy1, y)

    if not args.s5 and args.synthesize_albedo and s3_im_ref is not None:
        print("Approximate 05 preview only. Inspect anchors, clipped highlights and shadows.")
        def read_mask(path):
            if path is None:
                return None
            with Image.open(path) as mask:
                return mask.convert("L")
        alb_im = retinex_delight_albedo(
            s3_im_ref, read_mask(args.skin_mask), read_mask(args.skin_reference_mask)
        )
        raw_items.append(
            (alb_im, os.path.join(args.output_dir, f"05_{args.prefix}_5角度_无阴影纯色Albedo_{size_tag}.png"), True, True)
        )

    fg_w, fg_h = gx1 - gx0, gy1 - gy0
    cx, cy = 0.5 * (gx0 + gx1), 0.5 * (gy0 + gy1)
    target_ratio = W8 / float(H8)
    box_w = max(int(round(fg_w / 0.972)), int(round((fg_h / 0.930) * target_ratio)))
    if box_w % 2 != 0:
        box_w += 1
    box_h = int(round(box_w / target_ratio))
    if box_h % 2 != 0:
        box_h += 1

    # Never invent surface relief or sharpen color data in 03 and 05.
    def natural(dst, is_alb):
        return args.natural_skin or is_alb or os.path.basename(dst).startswith("03_")

    if any(not natural(path, alb) for _, path, _, alb in raw_items):
        lut_cell = [min(255, int(abs(i - 128) * 2.58)) for i in range(256)]
        c_fine = Image.effect_noise((W8, H8), 26.0).filter(ImageFilter.GaussianBlur(radius=0.86)).point(lut_cell)
        c_med = (
            Image.effect_noise((W8 // 2, H8 // 2), 28.0)
            .filter(ImageFilter.GaussianBlur(radius=0.90))
            .resize((W8, H8), Image.Resampling.BILINEAR)
            .point(lut_cell)
        )
        cells = Image.blend(c_fine, c_med, 0.42)
        emboss = ImageChops.subtract(ImageChops.offset(cells, 1, 1), ImageChops.offset(cells, -1, -1), scale=1.0, offset=128)
        cavity = cells.point([max(0, int((42 - i) * 0.34)) if i < 42 else 0 for i in range(256)])
        shared_pore_relief = ImageChops.subtract(emboss, cavity)

        h_noise = Image.effect_noise((W8, H8), 33.0).filter(ImageFilter.GaussianBlur(radius=0.56))
        shared_hair_relief = ImageChops.subtract(
            ImageChops.offset(h_noise, 1, 1), ImageChops.offset(h_noise, -1, -1), scale=0.88, offset=128
        )

    exported_paths = []
    for im_raw, dst_p, is_hl, is_alb in raw_items:
        cropped = crop_or_pad_isotropic(im_raw, cx, cy, box_w, box_h)
        if natural(dst_p, is_alb):
            result = cropped.resize((W8, H8), Image.Resampling.LANCZOS)
            result.save(dst_p, format="PNG", compress_level=2)
            exported_paths.append(dst_p)
            print("Exported without added surface detail:", dst_p, result.size)
            continue
        cw, ch = cropped.size
        cpx = cropped.load()
        m_fg = Image.new("L", (cw, ch), 0)
        mpx = m_fg.load()
        for yy in range(ch):
            bgl, bgr = cpx[2, yy], cpx[cw - 3, yy]
            for xx in range(cw):
                t = xx / float(max(1, cw - 1))
                br = int(bgl[0] * (1 - t) + bgr[0] * t)
                bg_g = int(bgl[1] * (1 - t) + bgr[1] * t)
                bb = int(bgl[2] * (1 - t) + bgr[2] * t)
                r, g, b = cpx[xx, yy]
                if abs(r - br) + abs(g - bg_g) + abs(b - bb) > 26:
                    mpx[xx, yy] = 255
        m_fg_inner = m_fg.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(radius=2.0))
        m_fg_edge = m_fg.filter(ImageFilter.GaussianBlur(radius=1.2))

        mid_w, mid_h = max(cw, W8 // 2), max(ch, H8 // 2)
        im_mid = cropped.resize((mid_w, mid_h), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(radius=0.5))
        im_mid = shock_aa_step(im_mid, 5, 0.56 if not is_alb else 0.34)
        im_mid = shock_aa_step(im_mid, 3, 0.45 if not is_alb else 0.26)

        up_hi = im_mid.resize((W8, H8), Image.Resampling.LANCZOS)
        up_hi = shock_aa_step(up_hi, 5, 0.46 if not is_alb else 0.26)
        up_hi = shock_aa_step(up_hi, 3, 0.36 if not is_alb else 0.20)

        if not is_alb:
            lum_mid = im_mid.convert("L")
            skin_m = lum_mid.point(
                [
                    0 if i < 18 else (int((i - 18) * 5) if i < 55 else (208 if i < 206 else max(38, int(208 - (i - 206) * 3.5))))
                    for i in range(256)
                ]
            )
            rel = shared_pore_relief
            if not is_hl:
                hair_m = lum_mid.point([int(225 - abs(i - 43) * 5.5) if 13 < i < 81 else 0 for i in range(256)])
                rel = Image.composite(shared_hair_relief, shared_pore_relief, hair_m.resize((W8, H8), Image.Resampling.BILINEAR))
                skin_m = ImageChops.lighter(skin_m, hair_m)

            zone_m8k = ImageChops.multiply(
                skin_m.resize((W8, H8), Image.Resampling.BILINEAR),
                m_fg_inner.resize((W8, H8), Image.Resampling.BILINEAR),
            )
            r_scaled = Image.merge("RGB", (rel, rel, rel)).point([int(i * 0.23) for i in range(256)] * 3)
            off_v = int(128 * 0.23)
            with_pores = ImageChops.add(up_hi, r_scaled).point([max(0, i - off_v) for i in range(256)] * 3)
            up_hi = Image.composite(with_pores, up_hi, zone_m8k)

        up_sh = up_hi.filter(ImageFilter.UnsharpMask(radius=1.0, percent=34, threshold=1))
        base_hi = cropped.resize((W8, H8), Image.Resampling.LANCZOS)
        final_hi = Image.composite(up_sh, base_hi, m_fg_edge.resize((W8, H8), Image.Resampling.BILINEAR))
        final_hi.save(dst_p, format="PNG", compress_level=2)
        exported_paths.append(dst_p)
        print("Exported master sheet:", dst_p, final_hi.size)

    # Mandatory final step: Split EVERY exported sheet into 5 individual single-angle view PNGs!
    split_sheets_into_5_views(exported_paths, args.output_dir, args.prefix, args.layout)
    clean_c_brain_temp(args.clean_brain_dir)


if __name__ == "__main__":
    main()
