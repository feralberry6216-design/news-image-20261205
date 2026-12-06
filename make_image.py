#!/usr/bin/env python3
"""Draw entry.png: one image summing up Saturday 5 December 2026 world news.

Original artwork drawn with Pillow shapes and text only; no photographs,
no copied art. Run locally to regenerate entry.png (the graded entrypoint
is main.ts, which copies entry.png to /output/entry.png).
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 241, 227)
INK = (24, 28, 38)
RED = (178, 34, 34)
CREAM = (255, 252, 244)
GREY = (92, 96, 104)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, cx, cy, colour):
    """Simple geometric pictogram centred at (cx, cy), radius about 42."""
    if kind == "scales":  # justice
        d.line([(cx, cy - 38), (cx, cy + 30)], fill=colour, width=7)
        d.line([(cx - 38, cy - 26), (cx + 38, cy - 26)], fill=colour, width=7)
        d.ellipse([cx - 8, cy - 46, cx + 8, cy - 30], fill=colour)
        for sx in (cx - 38, cx + 38):
            d.line([(sx, cy - 26), (sx - 16, cy + 8)], fill=colour, width=4)
            d.line([(sx, cy - 26), (sx + 16, cy + 8)], fill=colour, width=4)
            d.pieslice([sx - 20, cy - 4, sx + 20, cy + 24], 0, 180, fill=colour)
        d.line([(cx - 24, cy + 38), (cx + 24, cy + 38)], fill=colour, width=8)
    elif kind == "chart":  # falling market line with a coin
        d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], outline=colour, width=7)
        pts = [(cx - 26, cy - 18), (cx - 8, cy - 4), (cx + 6, cy - 14), (cx + 26, cy + 20)]
        d.line(pts, fill=RED, width=8, joint="curve")
        d.polygon([(cx + 26, cy + 28), (cx + 12, cy + 20), (cx + 28, cy + 8)], fill=RED)
    elif kind == "building":  # embassy / columns
        d.polygon([(cx - 42, cy - 18), (cx, cy - 44), (cx + 42, cy - 18)], fill=colour)
        for dx in (-30, -10, 10, 30):
            d.rectangle([cx + dx - 5, cy - 10, cx + dx + 5, cy + 30], fill=colour)
        d.rectangle([cx - 42, cy + 32, cx + 42, cy + 42], fill=colour)
    elif kind == "ballot":  # coalition / vote
        d.rectangle([cx - 38, cy - 2, cx + 38, cy + 40], outline=colour, width=7)
        d.rectangle([cx - 22, cy - 42, cx + 22, cy + 6], fill=CREAM, outline=colour, width=5)
        d.line([(cx - 12, cy - 22), (cx - 3, cy - 12), (cx + 14, cy - 34)], fill=RED, width=7)
    elif kind == "globe":  # diplomacy
        d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], outline=colour, width=7)
        d.ellipse([cx - 18, cy - 40, cx + 18, cy + 40], outline=colour, width=4)
        d.line([(cx - 40, cy), (cx + 40, cy)], fill=colour, width=4)
        d.arc([cx - 40, cy - 26, cx + 40, cy + 14], 15, 165, fill=colour, width=4)
        d.arc([cx - 40, cy - 14, cx + 40, cy + 26], 195, 345, fill=colour, width=4)
    elif kind == "rain":  # storm over a tent
        d.ellipse([cx - 38, cy - 44, cx + 6, cy - 12], fill=colour)
        d.ellipse([cx - 12, cy - 50, cx + 38, cy - 10], fill=colour)
        d.rectangle([cx - 34, cy - 28, cx + 34, cy - 12], fill=colour)
        for dx in (-28, -8, 12, 30):
            d.line([(cx + dx, cy - 4), (cx + dx - 8, cy + 16)], fill=(52, 110, 180), width=6)
        d.polygon([(cx - 34, cy + 44), (cx, cy + 14), (cx + 34, cy + 44)], outline=INK, width=6)
        d.polygon([(cx - 10, cy + 44), (cx, cy + 26), (cx + 10, cy + 44)], fill=INK)


PANELS = [
    ("FORT HOOD, TEXAS", "First military execution since 1961",
     "Firing squad for Nidal Hasan, 1 p.m. Saturday; court declined to halt it.",
     "scales", (38, 64, 110)),
    ("MARKETS", "Bitcoin breaks $50,000",
     "Nvidia falls 7.8%, Nasdaq drops 2.4% as OpenAI misses revenue targets.",
     "chart", (150, 96, 16)),
    ("MOSCOW - KYIV", "Russia summons UK and French envoys",
     "Alleged Macron-Burnham transcript branded fake in London and Paris.",
     "building", (120, 44, 44)),
    ("JERUSALEM", "Eisenkot races a Sunday deadline",
     "His bid to replace Netanyahu hinges on two rabbis in their 90s.",
     "ballot", (32, 96, 84)),
    ("BEIJING - PYONGYANG", "Kim ends his China state visit",
     "Xi pledges 'steadfast support'; Beijing and Pyongyang deepen ties.",
     "globe", (150, 40, 60)),
    ("GAZA", "Winter rain floods the camps",
     "Storms swamp displacement tents, worsening conditions for families.",
     "rain", (52, 84, 120)),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 10], fill=RED)
    title = "THE WORLD IN ONE DAY"
    f_title = font(SERIF, 66)
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 24), title, font=f_title, fill=INK)
    d.rectangle([36, 108, W - 36, 164], fill=RED)
    date = "SATURDAY  -  5 DECEMBER 2026"
    f_date = font(SANS_B, 40)
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 116), date, font=f_date, fill=CREAM)

    # Six story panels, two columns by three rows
    margin, gap_x, gap_y = 36, 20, 18
    top, bottom = 176, 922
    pw = (W - 2 * margin - gap_x) // 2
    ph = (bottom - top - 2 * gap_y) // 3
    f_place = font(SANS_B, 23)
    f_head = font(SANS_B, 32)
    f_body = font(SANS, 23)
    for i, (place, head, body, icon, colour) in enumerate(PANELS):
        x = margin + (i % 2) * (pw + gap_x)
        y = top + (i // 2) * (ph + gap_y)
        d.rounded_rectangle([x, y, x + pw, y + ph], 14, fill=CREAM, outline=(205, 196, 175), width=2)
        d.rectangle([x, y, x + 10, y + ph], fill=colour)
        draw_icon(d, icon, x + 72, y + ph // 2, colour)
        tx = x + 136
        d.text((tx, y + 14), place, font=f_place, fill=colour)
        hy = y + 46
        for line in wrap(d, head, f_head, pw - 150):
            d.text((tx, hy), line, font=f_head, fill=INK)
            hy += 36
        by = hy + 6
        for line in wrap(d, body, f_body, pw - 150)[:4]:
            d.text((tx, by), line, font=f_body, fill=(52, 56, 64))
            by += 28

    # Footer ticker with the rest of the day at a glance
    d.rectangle([36, 930, W - 36, 992], fill=INK)
    f_tick = font(SANS_B, 24)
    ticker = ("ALSO: India hikes rates to 6%  -  4 cheetah cubs at Kuno, 66 in all  -  "
              "Joshua Wong appeals 10-year term  -  Putin to skip Florida G20  -  U.S. flu surges")
    lines = wrap(d, ticker, f_tick, W - 110)
    ty = 938 if len(lines) > 1 else 948
    for line in lines[:2]:
        lw = d.textlength(line, font=f_tick)
        d.text(((W - lw) / 2, ty), line, font=f_tick, fill=CREAM)
        ty += 30

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
