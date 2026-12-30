#!/usr/bin/env python3
"""五视图单排原像素分切。Python 3.9+，仅依赖 Pillow 9.1+。

python split_views_v1.0.py INPUT OUTPUT_DIR [--cuts x1,x2,x3,x4]
朝向由输入顺序决定。自动模式仅检测暗色实底的竖向空隙，不识别人脸。
手动模式跳过留白检测，切线为右侧分图第一列在原图的零基 x 坐标。
"""

import argparse
import json
from pathlib import Path
from statistics import median

from PIL import Image, ImageChops

VIEWS = ("01_front", "02_nose_left_45", "03_nose_left_90", "04_nose_right_90", "05_back")
MANIFEST = "split_views_v1.0.json"


def detect_cuts(image):
    """仅用 RGB 副本分析轮廓。每条切线两侧都应有贯穿全高的留白。"""
    if "transparency" in image.info or (
        "A" in image.getbands() and image.getchannel("A").getextrema()[0] < 255
    ):
        raise ValueError("自动检测需要不透明的暗色纯底")

    rgb = image.convert("RGB")
    w, h = rgb.size
    border = [rgb.getpixel((x, y)) for y in (0, h - 1) for x in range(w)]
    border.extend(rgb.getpixel((x, y)) for x in (0, w - 1) for y in range(h))
    bg = tuple(int(median(channel)) for channel in zip(*border))
    # 允许暗底的轻微 JPEG 噪点。边缘偏差过大时，拒绝猜测分界位置。
    tolerance = 16
    outliers = sum(max(abs(a - b) for a, b in zip(px, bg)) >= tolerance for px in border)
    if max(bg) > 100 or outliers > len(border) * 0.03:
        raise ValueError("背景过亮、颜色不稳定或主体接触图边")

    r, g, b = ImageChops.difference(rgb, Image.new("RGB", rgb.size, bg)).split()
    delta = ImageChops.lighter(ImageChops.lighter(r, g), b)
    mask = delta.point(lambda x: 255 if x >= tolerance else 0)
    # 只合并主体内的细缝。含前景像素的列不作为切线候选。
    min_gap = max(3, w // 250)
    spans = []
    for x, occupied in enumerate(mask.getprojection()[0]):
        if occupied:
            if not spans or x - spans[-1][1] >= min_gap:
                spans.append([x, x + 1])
            else:
                spans[-1][1] = x + 1

    if len(spans) != 5:
        raise ValueError(f"检测到 {len(spans)} 组轮廓，未找到可靠的四处留白，可能存在粘连或背景干扰")
    for left, right in spans:
        box = mask.crop((left, 0, right, h)).getbbox()
        if right - left < w / 50 or box[3] - box[1] < h / 5:
            raise ValueError("存在过窄或过矮的轮廓，无法确认五个主体")
    return [(a[1] + b[0]) // 2 for a, b in zip(spans, spans[1:])]


def split_views(source, destination, cuts=None):
    # Pillow 可能把 16 位 RGB PNG 解码为 8 位，先检查 IHDR，避免无提示降位。
    with source.open("rb") as stream:
        header = stream.read(25)
    if header.startswith(b"\x89PNG\r\n\x1a\n") and header[24:25] == b"\x10":
        raise ValueError("不支持 16 位 PNG，以免降低像素精度")
    with Image.open(source) as image:
        if image.mode not in ("L", "LA", "RGB", "RGBA") or getattr(image, "is_animated", False):
            raise ValueError("请使用 8 位灰度或 RGB 单帧图片，可带 Alpha 通道")
        if image.getexif().get(274, 1) != 1:
            raise ValueError("图片包含 EXIF 旋转或翻转标记，请先确认朝向并导出正向图片")
        w, h = image.size
        automatic = cuts is None
        if automatic:
            try:
                cuts = detect_cuts(image)
            except ValueError as exc:
                raise ValueError(f"{exc}。请检查原图或手动指定 --cuts x1,x2,x3,x4") from exc
        bounds = [0, *cuts, w]
        if len(cuts) != 4 or any(a >= b for a, b in zip(bounds, bounds[1:])):
            raise ValueError(f"切线必须满足 0 < x1 < x2 < x3 < x4 < {w}")

        views = [
            {"file": name + "_v1.0.png", "box": [left, 0, right, h]}
            for name, left, right in zip(VIEWS, bounds, bounds[1:])
        ]
        record = {
            "source": source.name,
            "size": [w, h],
            "mode": image.mode,
            "method": "auto" if automatic else "manual",
            "cuts": cuts,
            "box_format": "[left, top, right, bottom], zero-based, right and bottom exclusive",
            "views": views,
        }
        destination.mkdir(parents=True, exist_ok=True)
        for name in [v["file"] for v in views] + [MANIFEST]:
            if (destination / name).exists():
                raise FileExistsError(f"拒绝覆盖 {destination / name}，请更换输出目录")

        created = []
        try:
            for view in views:
                path = destination / view["file"]
                with path.open("xb") as stream:
                    created.append(path)
                    image.crop(view["box"]).save(stream, format="PNG")
            path = destination / MANIFEST
            with path.open("x", encoding="utf-8") as stream:
                created.append(path)
                json.dump(record, stream, ensure_ascii=False, indent=2)
                stream.write("\n")
        except BaseException:
            for path in created:
                path.unlink(missing_ok=True)
            raise
        return cuts


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", type=Path, metavar="INPUT")
    parser.add_argument("output", type=Path, metavar="OUTPUT_DIR")
    parser.add_argument("--cuts", metavar="x1,x2,x3,x4", help="从左至右的四条整数切线，单位为像素")
    args = parser.parse_args()
    cuts = None
    if args.cuts is not None:
        try:
            cuts = [int(x) for x in args.cuts.split(",")]
        except ValueError:
            parser.error("--cuts 需要四个逗号分隔的整数")
    try:
        cuts = split_views(args.input, args.output, cuts)
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        parser.error(str(exc))
    print(f"切线 {cuts}，已输出五张 PNG 和 {args.output / MANIFEST}")


if __name__ == "__main__":
    main()
