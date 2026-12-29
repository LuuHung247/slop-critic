#!/usr/bin/env python3
"""Prepare a picture for close reading.

  look.py PICTURE -o DIR              overview with a grid, value/mirror sheet, detail map, zoom tiles
  look.py PICTURE -o DIR --crop B2 C3 one zoom from cell B2 to cell C3 (or --box 10,20,45,60 in percent)
  look.py PICTURE -o DIR --check "who holds this brush?=40,30,60,55" "how many ravens?=0,20,50,70"
                                      one sheet with a crop above each question, to verify a finished text
  --lift                              open up the shadows of a dark picture (works with every form)
"""
import argparse, re, sys
from pathlib import Path
from PIL import Image, ImageCms, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageStat

COLS, ROWS = 6, 6
VIEW = 1400          # long edge of every sheet
MAX_PIXELS = 60_000_000
LIFT_GAMMA = 0.45
TILE = 2             # cells per zoom tile; nine tiles even for a small file, because small faults drown in a big tile


def font(size):
    try:
        return ImageFont.truetype("DejaVuSans-Bold.ttf", size)
    except OSError:
        return ImageFont.load_default()


def fit(im, edge):
    scale = edge / max(im.size)
    return im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.LANCZOS)


def label(draw, xy, text, size):
    f = font(size)
    box = draw.textbbox(xy, text, font=f)
    draw.rectangle((box[0] - 3, box[1] - 2, box[2] + 3, box[3] + 2), fill="black")
    draw.text(xy, text, font=f, fill="yellow")


def cell(name):
    m = re.fullmatch(r"([A-F])([1-6])", name.upper())
    if not m:
        sys.exit(f"Bad cell {name!r}: use A1 to F6 (letter = column, number = row).")
    return ord(m[1]) - 65, int(m[2]) - 1


def crop(im, box, pad=0.0):
    """box in fractions of the picture"""
    x0, y0, x1, y1 = box
    x0, y0, x1, y1 = max(0, x0 - pad), max(0, y0 - pad), min(1, x1 + pad), min(1, y1 + pad)
    if x1 <= x0 or y1 <= y0:
        sys.exit("Empty crop box.")
    return im.crop((int(x0 * im.width), int(y0 * im.height), max(int(x0 * im.width) + 1, round(x1 * im.width)),
                    max(int(y0 * im.height) + 1, round(y1 * im.height))))


def overview(im):
    v = fit(im, VIEW).convert("RGB")
    d = ImageDraw.Draw(v, "RGBA")
    for c in range(1, COLS):
        d.line((v.width * c / COLS, 0, v.width * c / COLS, v.height), fill=(255, 255, 0, 90))
    for r in range(1, ROWS):
        d.line((0, v.height * r / ROWS, v.width, v.height * r / ROWS), fill=(255, 255, 0, 90))
    for c in range(COLS):
        for r in range(ROWS):
            label(d, (v.width * c / COLS + 5, v.height * r / ROWS + 4), f"{chr(65 + c)}{r + 1}", 15)
    return v


def sheet(panels, per_row=2):
    w, h = max(p.width for _, p in panels), max(p.height for _, p in panels)
    rows = -(-len(panels) // per_row)
    out = Image.new("RGB", (w * per_row, (h + 26) * rows), "white")
    d = ImageDraw.Draw(out)
    for i, (name, p) in enumerate(panels):
        x, y = (i % per_row) * w, (i // per_row) * (h + 26)
        d.text((x + 6, y + 4), name, font=font(15), fill="black")
        out.paste(p.convert("RGB"), (x, y + 26))
    return out


def parse_box(text):
    try:
        x0, y0, x1, y1 = (float(x) / 100 for x in text.split(","))
    except ValueError:
        sys.exit(f"Bad box {text!r}: four numbers x0,y0,x1,y1 in percent.")
    return x0, y0, x1, y1


def check_sheet(im, items):
    panels = []
    for i, item in enumerate(items, 1):
        question, sep, box = item.rpartition("=")
        if not sep:
            sys.exit(f"Bad check {item!r}: write \"question=x0,y0,x1,y1\".")
        panels.append((f"{i}. {question}", fit(crop(im, parse_box(box), 0.02), 640)))
    return sheet(panels)


def detail_map(grey):
    """local edge strength, blurred so that it shows busy and calm areas"""
    edges = grey.filter(ImageFilter.FIND_EDGES)
    ImageDraw.Draw(edges).rectangle((0, 0, edges.width - 1, edges.height - 1), outline=0)
    return edges.filter(ImageFilter.GaussianBlur(9))


def percentile(im, share):
    hist, seen = im.histogram(), 0
    for value, n in enumerate(hist):
        seen += n
        if seen >= share * im.width * im.height:
            return value
    return 255


def yellow_shift(im):
    to_lab = ImageCms.buildTransform(ImageCms.createProfile("sRGB"), ImageCms.createProfile("LAB"), "RGB", "LAB")
    b = ImageCms.applyTransform(im, to_lab).split()[2]      # stored with 128 as neutral
    total = sum(n * (v - 128) for v, n in enumerate(b.histogram()))
    return total / (im.width * im.height)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("picture")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--crop", nargs="+", metavar="CELL", help="one or two cells, e.g. B2 C3")
    ap.add_argument("--box", nargs="+", help="x0,y0,x1,y1 in percent, one or more")
    ap.add_argument("--check", nargs="+", metavar="QUESTION=BOX", help="proof sheet, one crop for each question")
    ap.add_argument("--lift", action="store_true", help="open up the shadows")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    Image.MAX_IMAGE_PIXELS = MAX_PIXELS
    try:
        im = ImageOps.exif_transpose(Image.open(a.picture)).convert("RGB")
    except (OSError, Image.DecompressionBombError) as e:
        sys.exit(f"Cannot read the picture: {e}")
    if a.lift:
        im = im.point([round(255 * (v / 255) ** LIFT_GAMMA) for v in range(256)] * 3)

    if a.check:
        done = len(list(out.glob("check_*.jpg")))       # keep earlier sheets
        for n in range(0, len(a.check), 6):
            p = out / f"check_{done + n // 6 + 1}.jpg"
            check_sheet(im, a.check[n:n + 6]).save(p, quality=90)
            print(p)
        return

    if a.crop or a.box:
        mark = "lift_" if a.lift else ""
        jobs = [(mark + "box_" + b.replace(",", "_"), parse_box(b), 0) for b in a.box or []]
        if a.crop:
            (c0, r0), (c1, r1) = cell(a.crop[0]), cell(a.crop[-1])
            box = (min(c0, c1) / COLS, min(r0, r1) / ROWS, (max(c0, c1) + 1) / COLS, (max(r0, r1) + 1) / ROWS)
            jobs.append((mark + "crop_" + "_".join(a.crop).upper(), box, 0.02))
        for name, box, pad in jobs:
            p = out / f"{name}.png"
            part = crop(im, box, pad)
            fit(part, 1100).save(p)
            print(f"{p}  ({part.width}x{part.height} source pixels)")
        return

    overview(im).save(out / "1_overview.jpg", quality=90)
    small = fit(im, 640)
    grey = ImageOps.grayscale(small)
    four = grey.filter(ImageFilter.GaussianBlur(2)).point(lambda v: (v // 64) * 85)
    squint = fit(small.filter(ImageFilter.GaussianBlur(14)), 640)
    sheet([("greyscale", grey), ("4 values", four), ("squint (blurred)", squint), ("mirrored", ImageOps.mirror(small))]
          ).save(out / "2_values.jpg", quality=88)

    busy_map = detail_map(grey)
    sat = small.convert("HSV").split()[1]
    sheet([("detail map (bright = busy)", ImageOps.autocontrast(busy_map, cutoff=1)), ("saturation map (bright = saturated)", sat)]).save(out / "3_detail.jpg", quality=88)

    tiles = []
    for r in range(0, ROWS, TILE):
        for c in range(0, COLS, TILE):
            box = (c / COLS, r / ROWS, (c + TILE) / COLS, (r + TILE) / ROWS)
            t = fit(crop(im, box, 0.03), 1000)
            name = f"{chr(65 + c)}{r + 1}-{chr(64 + c + TILE)}{r + TILE}"
            p = out / f"tile_{name}.jpg"
            t.save(p, quality=90)
            tiles.append(p.name)

    hist, area = grey.histogram(), grey.width * grey.height
    cells = [ImageStat.Stat(crop(busy_map, (c / COLS, r / ROWS, (c + 1) / COLS, (r + 1) / ROWS))).mean[0]
             for r in range(ROWS) for c in range(COLS)]
    busy = sum(v > 0.5 * max(cells) for v in cells) / len(cells)
    print(f"size: {im.width}x{im.height}" + ("  (small: do not judge fine texture or tiny details)" if max(im.size) < 900 else ""))
    print(f"value range (5th to 95th percentile, 0-255): {percentile(grey, .05)} to {percentile(grey, .95)}")
    print(f"near-black {sum(hist[:25]) / area:.0%}, near-white {sum(hist[231:]) / area:.0%} of the picture")
    print(f"mean yellow-blue shift (Lab b, + is yellow): {yellow_shift(small):+.0f}")
    print(f"cells at least half as busy as the busiest one: {busy:.0%}")
    print("sheets: 1_overview.jpg 2_values.jpg 3_detail.jpg")
    print("tiles: " + " ".join(tiles))


if __name__ == "__main__":
    main()
