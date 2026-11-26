"""Draws entry.png: one image that sums up the world's news of Wednesday 25 November 2026.

Run locally with Pillow installed (python gen.py). The entry itself (main.ts) only copies
the committed entry.png, so the graded program needs no Pillow, fonts or network.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FONT_DIR = "C:/Windows/Fonts/"
BOLD = FONT_DIR + "arialbd.ttf"
REG = FONT_DIR + "arial.ttf"
NARROW_BOLD = FONT_DIR + "ARIALNB.TTF"

BG = (246, 243, 236)
INK = (20, 24, 33)
HEADER = (16, 28, 52)
MUTED = (90, 96, 110)


def font(path, size):
    return ImageFont.truetype(path, size)


# Each story: region tag, tag colour, icon kind, headline lines.
STORIES = [
    ("USA · TRADE", (196, 40, 40), "tariff",
     ["Trump announces new", "tariffs on EU and China"]),
    ("SAUDI ARABIA · YEMEN", (214, 110, 20), "fire",
     ["Houthi drones target", "Ras Tanura oil refinery"]),
    ("RUSSIA · UKRAINE", (70, 80, 100), "graves",
     ["Leaked data: at least", "490,334 Russian war dead"]),
    ("ISRAEL", (30, 90, 170), "handshake",
     ["Eisenkot agrees coalition", "pact with Lieberman"]),
    ("PAKISTAN · CHINA", (20, 130, 90), "rocket",
     ["Pakistan's first astronaut", "enters orbit"]),
    ("SUDAN", (150, 60, 30), "drone",
     ["RSF drone strikes kill 19", "civilians in Damazin"]),
    ("COLOMBIA", (200, 150, 0), "hostage",
     ["All hostages freed after", "17-hour supermarket siege"]),
    ("DENMARK", (120, 40, 120), "gavel",
     ["Top court upholds caps", "on 'non-Western' tenants"]),
]


def icon(d, kind, cx, cy, col):
    """Draw a simple, legible pictogram centred on (cx, cy) in a ~90 px box."""
    if kind == "tariff":
        d.rounded_rectangle([cx - 40, cy - 30, cx + 40, cy + 34], 8, fill=col)
        d.text((cx, cy + 2), "%", font=font(BOLD, 50), fill="white", anchor="mm")
        d.polygon([(cx + 22, cy - 52), (cx + 44, cy - 30), (cx + 0, cy - 30)], fill=col)
    elif kind == "fire":
        d.rectangle([cx - 40, cy + 10, cx + 40, cy + 40], fill=MUTED)
        d.rectangle([cx - 30, cy - 20, cx - 18, cy + 10], fill=MUTED)
        d.rectangle([cx + 14, cy - 30, cx + 26, cy + 10], fill=MUTED)
        d.polygon([(cx - 22, cy + 10), (cx - 6, cy - 44), (cx + 4, cy - 14), (cx + 14, cy - 34),
                   (cx + 24, cy + 10)], fill=col)
        d.polygon([(cx - 10, cy + 10), (cx - 2, cy - 18), (cx + 10, cy + 10)], fill=(250, 210, 60))
    elif kind == "graves":
        for dx in (-30, 0, 30):
            d.rectangle([cx + dx - 4, cy - 30, cx + dx + 4, cy + 30], fill=col)
            d.rectangle([cx + dx - 14, cy - 18, cx + dx + 14, cy - 10], fill=col)
        d.rectangle([cx - 46, cy + 30, cx + 46, cy + 38], fill=col)
    elif kind == "handshake":
        d.ellipse([cx - 44, cy - 24, cx + 4, cy + 24], outline=col, width=9)
        d.ellipse([cx - 4, cy - 24, cx + 44, cy + 24], outline=col, width=9)
    elif kind == "rocket":
        d.polygon([(cx, cy - 46), (cx + 16, cy - 16), (cx + 16, cy + 22), (cx - 16, cy + 22),
                   (cx - 16, cy - 16)], fill=col)
        d.polygon([(cx - 16, cy + 2), (cx - 32, cy + 30), (cx - 16, cy + 22)], fill=col)
        d.polygon([(cx + 16, cy + 2), (cx + 32, cy + 30), (cx + 16, cy + 22)], fill=col)
        d.ellipse([cx - 7, cy - 18, cx + 7, cy - 4], fill="white")
        d.polygon([(cx - 10, cy + 24), (cx, cy + 46), (cx + 10, cy + 24)], fill=(240, 150, 30))
    elif kind == "drone":
        d.rectangle([cx - 14, cy - 8, cx + 14, cy + 8], fill=col)
        for sx in (-1, 1):
            d.line([(cx, cy), (cx + sx * 34, cy - 18)], fill=col, width=6)
            d.line([(cx, cy), (cx + sx * 34, cy + 18)], fill=col, width=6)
            d.ellipse([cx + sx * 34 - 12, cy - 22, cx + sx * 34 + 12, cy - 14], fill=col)
            d.ellipse([cx + sx * 34 - 12, cy + 14, cx + sx * 34 + 12, cy + 22], fill=col)
    elif kind == "hostage":
        d.rounded_rectangle([cx - 40, cy - 22, cx + 40, cy + 40], 6, outline=col, width=7)
        d.polygon([(cx - 46, cy - 22), (cx, cy - 48), (cx + 46, cy - 22)], fill=col)
        d.ellipse([cx - 12, cy - 6, cx + 12, cy + 18], fill=col)
        d.rectangle([cx - 16, cy + 18, cx + 16, cy + 40], fill=col)
    elif kind == "gavel":
        d.polygon([(cx - 36, cy - 24), (cx - 8, cy - 52), (cx + 14, cy - 30), (cx - 14, cy - 2)], fill=col)
        d.line([(cx - 4, cy - 16), (cx + 34, cy + 22)], fill=col, width=10)
        d.rectangle([cx - 44, cy + 32, cx + 20, cy + 42], fill=col)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header: what the image is and which day it sums up.
    d.rectangle([0, 0, W, 150], fill=HEADER)
    d.text((W // 2, 52), "THE WORLD ON", font=font(BOLD, 34), fill=(200, 210, 230), anchor="mm")
    d.text((W // 2, 106), "WEDNESDAY 25 NOVEMBER 2026", font=font(BOLD, 56), fill="white", anchor="mm")

    # Eight stories, two columns by four rows.
    top, bottom = 166, 980
    rows, cols = 4, 2
    gap = 12
    pw = (W - gap * (cols + 1)) // cols
    ph = (bottom - top - gap * (rows - 1)) // rows
    tag_f = font(BOLD, 21)
    head_f = font(NARROW_BOLD, 33)
    for i, (tag, col, kind, lines) in enumerate(STORIES):
        r, c = divmod(i, cols)
        x0 = gap + c * (pw + gap)
        y0 = top + r * (ph + gap)
        d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 14, fill="white", outline=(215, 210, 200), width=2)
        d.rounded_rectangle([x0, y0, x0 + 10, y0 + ph], 4, fill=col)
        icon(d, kind, x0 + 72, y0 + ph // 2 + 4, col)
        tx = x0 + 136
        d.text((tx, y0 + ph // 2 - 56), tag, font=tag_f, fill=col, anchor="lm")
        for j, line in enumerate(lines):
            d.text((tx, y0 + ph // 2 - 8 + j * 44), line, font=head_f, fill=INK, anchor="lm")

    d.text((W // 2, 1003), "Events of 25 Nov 2026 as reported by AP, BBC, Al Jazeera, France 24 and NYT",
           font=font(REG, 19), fill=MUTED, anchor="mm")

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
