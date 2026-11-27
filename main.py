"""THE WORLD TODAY — one-day world news front page, Friday 27 November 2026.

Draws a dense newspaper front page (1024x1024 PNG) from the embedded
stories.json and writes it to /output/entry.png (or MAKEFUN_OUTPUT_DIR).
Standard library + Pillow only; no network, no clock, no randomness, so two
runs write byte-identical output.
"""

import json
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 26
COL_W = 314
GUTTER = 15
COL_X = [MARGIN, MARGIN + COL_W + GUTTER, MARGIN + 2 * (COL_W + GUTTER)]
GRID_TOP = 218
GRID_BOTTOM = 940

PAPER = (248, 244, 233)
INK = (17, 17, 17)
RED = (178, 34, 34)
DARK = (26, 26, 26)
GREY = (90, 86, 76)
RULE = (120, 114, 100)

ROOT = Path(__file__).resolve().parent


def font(name, size):
    return ImageFont.truetype(str(ROOT / "fonts" / name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 54)
F_DATE = font("DejaVuSans-Bold.ttf", 15)
F_KICKER = font("DejaVuSans-Bold.ttf", 13)
F_LEAD = font("DejaVuSans-Bold.ttf", 23)
F_LEAD_SUM = font("DejaVuSans.ttf", 14)
F_TIME = font("DejaVuSans.ttf", 11)
F_SECT = font("DejaVuSans-Bold.ttf", 13)
F_HEAD = font("DejaVuSans-Bold.ttf", 12)
F_SUM = font("DejaVuSans.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 11)


def wrap(text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit in width px."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_globe(d, cx, cy, r):
    """Small vector globe: circle, meridians, parallels, dots."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=2)
    d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=INK, width=1)
    d.ellipse([cx - r, cy - r // 3, cx + r, cy + r // 3], outline=INK, width=1)
    d.line([cx - r, cy, cx + r, cy], fill=INK, width=1)
    d.line([cx, cy - r, cx, cy + r], fill=INK, width=1)
    for dx, dy in ((-14, -12), (10, -16), (16, 10), (-12, 14), (0, 0)):
        d.ellipse([cx + dx - 2, cy + dy - 2, cx + dx + 2, cy + dy + 2],
                  fill=RED)


def draw_skyline(d, y0, y1):
    """City skyline silhouette across the footer band."""
    d.rectangle([0, y0, W, y1], fill=DARK)
    heights = [26, 40, 18, 48, 32, 22, 44, 16, 36, 28, 52, 20, 38, 24,
               46, 30, 18, 42, 26, 34, 22, 48, 28, 36, 18, 40, 24, 30]
    x, i = 0, 0
    while x < W:
        bw = 30 + (i * 7) % 18
        bh = heights[i % len(heights)]
        d.rectangle([x, y1 - bh, x + bw, y1], fill=(58, 58, 58))
        for wy in range(y1 - bh + 5, y1 - 4, 9):
            for wx in range(x + 5, x + bw - 4, 9):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(232, 200, 90))
        x += bw + 6
        i += 1


def draw_stadium(d, x, y, w):
    """Small stadium bowl: tiered stands, pitch line, ball."""
    d.rectangle([x, y, x + w, y + 40], outline=INK, width=2)
    d.line([x, y + 12, x + w, y + 12], fill=GREY, width=1)
    d.line([x, y + 24, x + w, y + 24], fill=GREY, width=1)
    for tx in range(x + 10, x + w - 8, 18):
        d.line([tx, y + 2, tx, y + 10], fill=GREY, width=1)
        d.line([tx, y + 14, tx, y + 22], fill=GREY, width=1)
    d.ellipse([x + w // 2 - 8, y + 27, x + w // 2 + 8, y + 39],
              outline=INK, width=2)
    d.point((x + w // 2, y + 33), fill=INK)
    d.text((x, y + 46), "SPORT IN BRIEF", font=F_KICKER, fill=INK)


def main():
    data = json.loads((ROOT / "stories.json").read_text(encoding="utf-8"))
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ------------------------------------------------------
    draw_globe(d, 66, 50, 32)
    title = data["masthead"]
    tw = F_TITLE.getlength(title)
    d.text(((W - tw) / 2, 14), title, font=F_TITLE, fill=INK)
    d.text((W - MARGIN - 148, 30), "No. 331", font=F_KICKER, fill=GREY)
    d.text((W - MARGIN - 148, 50), "PRICE: ONE DAY", font=F_KICKER,
           fill=GREY)
    d.line([MARGIN, 96, W - MARGIN, 96], fill=INK, width=2)
    dateline = data["dateline"]
    dw = F_DATE.getlength(dateline)
    d.text(((W - dw) / 2, 104), dateline, font=F_DATE, fill=INK)
    d.line([MARGIN, 128, W - MARGIN, 128], fill=INK, width=1)

    # --- lead story ----------------------------------------------------
    lead = data["lead"]
    d.text((MARGIN, 138), lead["kicker"], font=F_KICKER, fill=RED)
    y = 158
    for line in wrap(lead["headline"], F_LEAD, W - 2 * MARGIN):
        d.text((MARGIN, y), line, font=F_LEAD, fill=INK)
        y += 27
    d.text((MARGIN, y + 2), lead["summary"], font=F_LEAD_SUM, fill=INK)
    d.line([MARGIN, 208, W - MARGIN, 208], fill=INK, width=1)

    # --- UTC timeline strip --------------------------------------------
    d.rectangle([0, GRID_TOP - 2, W, GRID_TOP + 26], fill=DARK)
    parts = ["%s  %s" % (t, e) for t, e in data["timeline"]]
    strip = "  •  ".join(parts)
    sw = F_TIME.getlength(strip)
    d.text(((W - sw) / 2, GRID_TOP + 5), strip, font=F_TIME,
           fill=(248, 244, 233))

    grid_top = GRID_TOP + 36
    # --- story columns --------------------------------------------------
    for ci, column in enumerate(data["columns"]):
        x = COL_X[ci]
        y = grid_top
        for section in column["sections"]:
            d.text((x, y), section["name"], font=F_SECT, fill=RED)
            y += 17
            d.line([x, y, x + COL_W, y], fill=RULE, width=1)
            y += 6
            for story in section["stories"]:
                head = "%s — %s" % (story["tag"], story["headline"])
                head_lines = wrap(head, F_HEAD, COL_W)[:2]
                sum_lines = wrap(story["summary"], F_SUM, COL_W)[:2]
                for line in head_lines:
                    d.text((x, y), line, font=F_HEAD, fill=INK)
                    y += 14
                for line in sum_lines:
                    d.text((x, y), line, font=F_SUM, fill=(40, 40, 40))
                    y += 12
                y += 5
        if y > GRID_BOTTOM:
            raise SystemExit("column %d overflows grid by %d px"
                             % (ci, y - GRID_BOTTOM))
        if ci == 2 and y < GRID_BOTTOM - 70:
            draw_stadium(d, x, y + 8, COL_W)

    # --- footer: skyline + date check -----------------------------------
    draw_skyline(d, 946, 978)
    foot_lines = wrap(data["footer"], F_FOOT, W - 2 * MARGIN)
    y = 984
    for line in foot_lines:
        fw = F_FOOT.getlength(line)
        d.text(((W - fw) / 2, y), line, font=F_FOOT, fill=GREY)
        y += 15

    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    img.save(os.path.join(outdir, "entry.png"), format="PNG",
             optimize=True)


if __name__ == "__main__":
    main()
