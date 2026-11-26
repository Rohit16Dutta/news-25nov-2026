"""Draws entry.png: a one-page broadsheet of the world's news of Wednesday 25 November 2026.

Run locally with Pillow installed (python gen.py). The entry itself (main.ts) only copies
the committed entry.png, so the graded program needs no Pillow, fonts or network.
Every story below was reported on 25 November 2026; stories first reported earlier are
listed in the DATE CHECK strip instead.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FD = "C:/Windows/Fonts/"
_cache = {}


def F(name, size):
    key = (name, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(FD + name, size)
    return _cache[key]


SERIF_B = "georgiab.ttf"
SERIF_I = "georgiai.ttf"
SANS = "arial.ttf"
SANS_B = "arialbd.ttf"
NARROW = "ARIALN.TTF"
NARROW_B = "ARIALNB.TTF"

PAPER = (250, 246, 238)
CARD = (255, 253, 248)
INK = (22, 24, 30)
SOFT = (88, 92, 102)
RULE = (214, 206, 192)
NAVY = (18, 30, 54)

REGION = {
    "AMERICAS": (36, 90, 170),
    "EUROPE": (110, 60, 150),
    "MIDEAST": (196, 92, 24),
    "AFRICA": (150, 70, 40),
    "ASIA": (18, 128, 110),
    "SPACE": (40, 40, 90),
}
TAG = {"OFFICIAL": (32, 120, 70), "REPORTED": (170, 110, 20), "CLAIM": (180, 40, 40)}

# (region, place, how sure, headline, body, sources, scene, lon, lat)
STORIES = [
    ("AMERICAS", "WASHINGTON · TRADE", "REPORTED",
     "Trump announces new tariffs on EU and China",
     "Duties follow a months-long US probe of industrial subsidies in 16 economies; Brazil's jets also targeted.",
     "France 24 · AP", "tariff", -77.0, 38.9),
    ("MIDEAST", "RAS TANURA · SAUDI ARABIA", "CLAIM",
     "Houthi drones target Saudi oil refinery",
     "Houthis say fires broke out at Ras Tanura; Saudi-led coalition says four drones were shot down.",
     "Just Security · Democracy Now", "refinery", 50.2, 26.6),
    ("SPACE", "CHINA · PAKISTAN", "REPORTED",
     "Pakistan's first astronaut enters orbit",
     "A Pakistani payload specialist flies on China's Shenzhou-24 to the Tiangong space station.",
     "Al Jazeera", "rocket", 100.3, 41.0),
    ("EUROPE", "RUSSIA · UKRAINE", "REPORTED",
     "Leaked data: 490,334+ Russian war dead",
     "BBC analysis of hacked state death records.",
     "BBC", "graves", 37.6, 55.8),
    ("MIDEAST", "STRAIT OF HORMUZ", "CLAIM",
     "Two tankers hit mines, catch fire",
     "Iran's IRGC says they took an 'unauthorized route'.",
     "Just Security", "tankers", 56.3, 26.5),
    ("AFRICA", "BENGHAZI · LIBYA", "OFFICIAL",
     "Libyan army vows to hit back at Ukraine",
     "Two officers killed by drone strike on Russian ship.",
     "Just Security · DN", "ship", 20.1, 32.1),
    ("MIDEAST", "ISRAEL · POLITICS", "REPORTED",
     "Eisenkot seals coalition pact with Lieberman",
     "Ex-army chief edges closer to forming government.",
     "Long Story Short", "pact", 35.2, 31.8),
    ("AFRICA", "DAMAZIN · SUDAN", "REPORTED",
     "RSF drone strikes kill 19 civilians",
     "20 more wounded across two cities.",
     "Emergency Lawyers via JS", "drone", 34.4, 11.8),
    ("AMERICAS", "COLOMBIA", "OFFICIAL",
     "All hostages freed after 17-hour siege",
     "Forces storm supermarket; separate bomb hurts 23.",
     "Al Jazeera · Korea Herald", "siege", -74.1, 4.6),
    ("EUROPE", "COPENHAGEN · DENMARK", "OFFICIAL",
     "Top court backs 'non-Western' housing caps",
     "Supreme Court upholds public-housing law.",
     "Long Story Short", "court", 12.6, 55.7),
    ("ASIA", "PYONGYANG · N. KOREA", "OFFICIAL",
     "North Korea expels Swiss diplomat",
     "Orders Switzerland's new office closed.",
     "Long Story Short · NC", "embassy", 125.7, 39.0),
    ("MIDEAST", "BAGHDAD · IRAQ", "OFFICIAL",
     "Court hands Kurdish oil to Baghdad",
     "Federal takeover of borders, oil fields sparks crisis.",
     "newscura", "oil", 44.4, 33.3),
    ("AMERICAS", "IOWA · USA", "OFFICIAL",
     "Army blows up 5 tonnes of lead azide",
     "Governor declares emergency in 3 counties.",
     "Democracy Now", "blast", -91.2, 40.9),
]

MORE = [
    ("EUROPE", "Odesa:", "Russian strike kills 2; Kyiv flats ablaze"),
    ("EUROPE", "Berlin:", "Merz warns Russia escalating 'massively'"),
    ("EUROPE", "Murmansk:", "Governor Chibis arrested for corruption"),
    ("EUROPE", "Brussels:", "NATO's Rutte vows defence against space threats"),
    ("EUROPE", "London:", "Poundland collapses; 11,000 jobs at risk"),
    ("MIDEAST", "Gaza:", "Israeli strikes kill 4 in al-Shati camp"),
    ("ASIA", "Shanghai:", "Party chief Chen Jining under investigation"),
    ("ASIA", "Kuala Lumpur:", "6,803 more Myanmar nationals to be sent home"),
    ("ASIA", "Jakarta:", "Ex-police chief named treason suspect"),
    ("ASIA", "Indonesia:", "Flooded mine collapses: 3 dead, dozens trapped"),
    ("AMERICAS", "Peru:", "Dozens of ports shut as huge waves hit coast"),
    ("AMERICAS", "Washington:", "SpaceX cleared for up to 1M satellites"),
    ("AMERICAS", "Washington:", "Trump floats pardon for Nvidia's Huang"),
    ("AMERICAS", "Brasília:", "US proposes 10% duty on Brazilian aircraft"),
    ("AMERICAS", "Boston:", "Massachusetts sues over ICE court arrests"),
    ("AFRICA", "Rome/WFP:", "War disrupts food aid for 7.3M, WFP warns"),
]

FIGURES = [
    ("490,334", "Russian war dead, leaked records (BBC)", "EUROPE"),
    ("19", "civilians killed by RSF drones, Damazin", "AFRICA"),
    ("17 hrs", "Colombia supermarket siege, all freed", "AMERICAS"),
    ("2", "tankers ablaze after mines in Hormuz", "MIDEAST"),
    ("6,803", "Myanmar nationals Malaysia will deport", "ASIA"),
    ("11,000", "UK jobs at risk as Poundland collapses", "EUROPE"),
]

# Very rough continent outlines (lon, lat) for the locator map.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-95, 72), (-75, 68), (-55, 52), (-80, 25), (-97, 18), (-83, 8), (-105, 22),
     (-125, 40), (-140, 60)],
    [(-80, 10), (-60, 8), (-35, -7), (-40, -22), (-57, -35), (-68, -55), (-75, -45), (-72, -18), (-81, -4)],
    [(-10, 36), (-17, 15), (-8, 4), (10, 4), (12, -6), (18, -35), (32, -28), (40, -15), (51, 11), (43, 12),
     (32, 31), (10, 37)],
    [(-10, 37), (-9, 44), (-4, 48), (5, 52), (8, 57), (5, 62), (25, 71), (40, 67), (60, 68), (100, 77),
     (140, 72), (180, 68), (160, 58), (140, 52), (130, 42), (122, 30), (110, 20), (105, 9), (98, 15),
     (80, 8), (72, 20), (57, 25), (52, 13), (43, 13), (35, 30), (27, 37), (12, 44), (3, 43)],
    [(114, -22), (122, -18), (136, -12), (143, -11), (153, -27), (147, -38), (138, -34), (115, -34)],
    [(-50, 60), (-25, 70), (-20, 80), (-60, 82), (-72, 77)],
]


def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, font, width, fill, lh, max_lines):
    lines = wrap(d, text, font, width)[:max_lines]
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + len(lines) * lh


# ---------------------------------------------------------------- scenes
def scene(d, kind, box, col):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    s = h / 130  # scale relative to a hero illustration
    def P(px, py):  # proportional point inside the box
        return (x0 + px * w, y0 + py * h)
    if kind == "tariff":
        d.rectangle(box, fill=(214, 228, 240))
        d.rectangle([x0, y0 + h * 0.72, x1, y1], fill=(40, 80, 130))
        d.polygon([P(.12, .62), P(.88, .62), P(.80, .80), P(.18, .80)], fill=(60, 60, 70))
        colors = [(196, 60, 50), (40, 110, 170), (230, 170, 30), (40, 140, 90), (120, 70, 150)]
        for r in range(2):
            for c in range(7):
                bx = x0 + w * (.18 + c * .09)
                by = y0 + h * (.40 + r * .11)
                d.rectangle([bx, by, bx + w * .085, by + h * .1], fill=colors[(r * 3 + c) % 5], outline="white")
        d.ellipse([P(.70, .05)[0], P(.70, .05)[1], P(.70, .05)[0] + 46 * s, P(.70, .05)[1] + 46 * s], fill=col)
        d.text((P(.70, .05)[0] + 23 * s, P(.70, .05)[1] + 23 * s), "%", font=F(SANS_B, int(28 * s)), fill="white", anchor="mm")
        d.text(P(.05, .08), "EU · CHINA", font=F(SANS_B, int(15 * s)), fill=INK)
    elif kind == "refinery":
        d.rectangle(box, fill=(250, 226, 196))
        d.rectangle([x0, y0 + h * .78, x1, y1], fill=(120, 100, 80))
        for i, tx in enumerate((.10, .30, .50)):
            d.rectangle([P(tx, .52), P(tx + .14, .80)], fill=(150, 150, 160))
            d.ellipse([P(tx, .47), P(tx + .14, .57)], fill=(170, 170, 180))
        d.rectangle([P(.72, .30), P(.76, .80)], fill=(110, 110, 120))
        d.rectangle([P(.82, .40), P(.86, .80)], fill=(110, 110, 120))
        d.polygon([P(.60, .78), P(.66, .38), P(.70, .55), P(.75, .22), P(.80, .50), P(.86, .32), P(.92, .78)], fill=(230, 90, 20))
        d.polygon([P(.68, .78), P(.74, .52), P(.80, .78)], fill=(250, 200, 50))
        for dx, dy in ((.15, .15), (.33, .25), (.48, .12), (.30, .08)):
            px, py = P(dx, dy)
            r = 8 * s
            d.line([(px - r, py - r), (px + r, py + r)], fill=INK, width=max(2, int(3 * s)))
            d.line([(px - r, py + r), (px + r, py - r)], fill=INK, width=max(2, int(3 * s)))
        d.text(P(.05, .30), "4 DOWNED", font=F(SANS_B, int(13 * s)), fill=INK)
    elif kind == "rocket":
        d.rectangle(box, fill=(14, 20, 44))
        for i in range(28):
            sx = x0 + (i * 53 % w)
            sy = y0 + (i * 37 % int(h * .6))
            d.point((sx, sy), fill="white")
            d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 220, 255))
        d.ellipse([x0 - w * .3, y0 + h * .78, x1 + w * .3, y0 + h * 1.9], fill=(40, 110, 180))
        rx, ry = x0 + w * .38, y0 + h * .55
        d.polygon([(rx, ry - 50 * s), (rx + 13 * s, ry - 25 * s), (rx + 13 * s, ry + 18 * s), (rx - 13 * s, ry + 18 * s), (rx - 13 * s, ry - 25 * s)], fill=(235, 235, 240))
        d.polygon([(rx - 13 * s, ry), (rx - 26 * s, ry + 24 * s), (rx - 13 * s, ry + 18 * s)], fill=(200, 40, 40))
        d.polygon([(rx + 13 * s, ry), (rx + 26 * s, ry + 24 * s), (rx + 13 * s, ry + 18 * s)], fill=(200, 40, 40))
        d.polygon([(rx - 8 * s, ry + 20 * s), (rx, ry + 44 * s), (rx + 8 * s, ry + 20 * s)], fill=(250, 160, 30))
        # station: core module with two solar wings
        tx, ty = x0 + w * .74, y0 + h * .28
        d.rectangle([tx - 18 * s, ty - 5 * s, tx + 18 * s, ty + 5 * s], fill=(210, 210, 220))
        d.rectangle([tx - 44 * s, ty - 12 * s, tx - 22 * s, ty + 12 * s], fill=(60, 110, 200))
        d.rectangle([tx + 22 * s, ty - 12 * s, tx + 44 * s, ty + 12 * s], fill=(60, 110, 200))
        d.text((tx, ty + 24 * s), "TIANGONG", font=F(SANS_B, int(11 * s)), fill=(200, 210, 240), anchor="mm")
        # flags: Pakistan and China
        fx, fy = x0 + 8, y0 + 8
        d.rectangle([fx, fy, fx + 30 * s, fy + 20 * s], fill=(1, 102, 51))
        d.rectangle([fx, fy, fx + 8 * s, fy + 20 * s], fill="white")
        d.ellipse([fx + 13 * s, fy + 5 * s, fx + 23 * s, fy + 15 * s], fill="white")
        d.rectangle([fx + 36 * s, fy, fx + 66 * s, fy + 20 * s], fill=(222, 41, 16))
        d.text((fx + 43 * s, fy + 7 * s), "★", font=F("seguisym.ttf", int(10 * s)), fill=(255, 222, 0), anchor="mm")
    elif kind == "graves":
        d.rectangle(box, fill=(225, 226, 230))
        d.rectangle([x0, y0 + h * .80, x1, y1], fill=(120, 130, 110))
        for r, yy in enumerate((.48, .66)):
            for c in range(9):
                gx = x0 + w * (.06 + c * .11 + r * .05)
                gy = y0 + h * yy
                d.rectangle([gx - 2 * s, gy - 14 * s, gx + 2 * s, gy + 12 * s], fill=(70, 75, 90))
                d.rectangle([gx - 8 * s, gy - 8 * s, gx + 8 * s, gy - 4 * s], fill=(70, 75, 90))
        d.text((cx, y0 + h * .2), "490,334", font=F(SERIF_B, int(30 * s)), fill=(150, 20, 20), anchor="mm")
    elif kind == "tankers":
        d.rectangle(box, fill=(40, 70, 110))
        d.rectangle([x0, y0, x1, y0 + h * .45], fill=(240, 196, 150))
        for tx in (.10, .55):
            d.polygon([P(tx, .58), P(tx + .38, .58), P(tx + .34, .75), P(tx + .03, .75)], fill=(60, 30, 30))
            d.rectangle([P(tx + .28, .44), P(tx + .34, .58)], fill="white")
            d.polygon([P(tx + .06, .58), P(tx + .11, .24), P(tx + .15, .40), P(tx + .20, .14), P(tx + .26, .58)], fill=(240, 100, 20))
            d.polygon([P(tx + .11, .58), P(tx + .16, .40), P(tx + .21, .58)], fill=(255, 210, 60))
    elif kind == "ship":
        d.rectangle(box, fill=(200, 224, 240))
        d.rectangle([x0, y0 + h * .70, x1, y1], fill=(40, 90, 140))
        d.polygon([P(.08, .56), P(.82, .56), P(.74, .76), P(.14, .76)], fill=(90, 100, 110))
        d.rectangle([P(.38, .36), P(.56, .56)], fill=(110, 120, 130))
        d.rectangle([P(.46, .20), P(.49, .36)], fill=(110, 120, 130))
        px, py = P(.82, .18)
        d.polygon([(px - 14 * s, py), (px + 14 * s, py - 4 * s), (px + 14 * s, py + 4 * s)], fill=INK)
        d.line([P(.78, .22), P(.56, .40)], fill=(200, 60, 40), width=max(1, int(2 * s)))
        d.polygon([P(.50, .44), P(.56, .30), P(.62, .44)], fill=(240, 110, 30))
    elif kind == "pact":
        d.rectangle(box, fill=(222, 232, 248))
        for fx, c2 in ((.33, (30, 70, 150)), (.67, (60, 60, 80))):
            px, py = P(fx, .38)
            d.ellipse([px - 11 * s, py - 11 * s, px + 11 * s, py + 11 * s], fill=c2)
            d.rounded_rectangle([px - 18 * s, py + 14 * s, px + 18 * s, py + 50 * s], 8, fill=c2)
        d.line([P(.40, .62), P(.60, .62)], fill=(240, 200, 150), width=max(3, int(7 * s)))
        d.rectangle([P(.15, .82), P(.85, .92)], fill=(30, 70, 150))
        d.text(P(.50, .87), "COALITION PACT", font=F(SANS_B, int(10 * s)), fill="white", anchor="mm")
    elif kind == "drone":
        d.rectangle(box, fill=(238, 220, 196))
        for bx, bh in ((.05, .35), (.22, .25), (.38, .42), (.58, .30), (.76, .38)):
            d.rectangle([P(bx, 1 - bh), P(bx + .14, 1)], fill=(170, 140, 110))
        px, py = P(.50, .25)
        d.rectangle([px - 8 * s, py - 4 * s, px + 8 * s, py + 4 * s], fill=INK)
        for sx in (-1, 1):
            d.line([(px, py), (px + sx * 22 * s, py - 8 * s)], fill=INK, width=max(1, int(3 * s)))
            d.ellipse([px + sx * 22 * s - 7 * s, py - 11 * s, px + sx * 22 * s + 7 * s, py - 5 * s], fill=INK)
        d.text(P(.06, .10), "19 KILLED", font=F(SANS_B, int(14 * s)), fill=(160, 30, 20))
    elif kind == "siege":
        d.rectangle(box, fill=(232, 236, 222))
        d.rectangle([P(.10, .34), P(.90, .92)], fill=(250, 250, 245), outline=(120, 120, 110), width=2)
        d.rectangle([P(.10, .24), P(.90, .36)], fill=(200, 150, 0))
        d.text(P(.50, .30), "SUPERMARKET", font=F(SANS_B, int(10 * s)), fill="white", anchor="mm")
        d.rectangle([P(.40, .56), P(.60, .92)], fill=(110, 140, 170))
        cx2, cy2 = P(.80, .14)
        r = 12 * s
        d.ellipse([cx2 - r, cy2 - r, cx2 + r, cy2 + r], fill="white", outline=INK, width=2)
        d.line([(cx2, cy2), (cx2, cy2 - r * .7)], fill=INK, width=2)
        d.line([(cx2, cy2), (cx2 + r * .6, cy2)], fill=INK, width=2)
        d.text(P(.06, .06), "17 HRS", font=F(SANS_B, int(13 * s)), fill=INK)
    elif kind == "court":
        d.rectangle(box, fill=(236, 226, 240))
        d.polygon([P(.12, .30), P(.50, .10), P(.88, .30)], fill=(120, 60, 140))
        d.rectangle([P(.14, .32), P(.86, .36)], fill=(120, 60, 140))
        for c in range(5):
            d.rectangle([P(.18 + c * .14, .38), P(.24 + c * .14, .80)], fill=(150, 100, 170))
        d.rectangle([P(.10, .82), P(.90, .90)], fill=(120, 60, 140))
    elif kind == "embassy":
        d.rectangle(box, fill=(226, 232, 238))
        d.rectangle([P(.18, .34), P(.82, .90)], fill=(200, 200, 205))
        for c in range(4):
            d.rectangle([P(.24 + c * .15, .46), P(.32 + c * .15, .62)], fill=(150, 160, 175))
        fx, fy = P(.40, .06)
        fs = 24 * s
        d.rectangle([fx, fy, fx + fs, fy + fs], fill=(218, 41, 28))
        d.rectangle([fx + fs * .42, fy + fs * .18, fx + fs * .58, fy + fs * .82], fill="white")
        d.rectangle([fx + fs * .18, fy + fs * .42, fx + fs * .82, fy + fs * .58], fill="white")
        d.line([P(.18, .34), P(.82, .90)], fill=(190, 30, 30), width=max(2, int(4 * s)))
        d.line([P(.82, .34), P(.18, .90)], fill=(190, 30, 30), width=max(2, int(4 * s)))
    elif kind == "oil":
        d.rectangle(box, fill=(244, 230, 200))
        d.rectangle([x0, y0 + h * .82, x1, y1], fill=(190, 160, 110))
        d.polygon([P(.20, .82), P(.30, .20), P(.40, .82)], outline=(60, 60, 60), width=max(2, int(3 * s)))
        d.line([P(.24, .55), P(.36, .55)], fill=(60, 60, 60), width=2)
        d.line([P(.55, .82), P(.55, .30)], fill=(196, 92, 24), width=max(2, int(3 * s)))
        d.line([P(.55, .30), P(.80, .30)], fill=(196, 92, 24), width=max(2, int(3 * s)))
        d.text(P(.67, .45), "BORDER", font=F(SANS_B, int(10 * s)), fill=(196, 92, 24), anchor="mm")
        d.text(P(.67, .62), "→ BAGHDAD", font=F(SANS_B, int(10 * s)), fill=INK, anchor="mm")
    elif kind == "blast":
        d.rectangle(box, fill=(214, 228, 236))
        d.rectangle([x0, y0 + h * .80, x1, y1], fill=(130, 150, 90))
        for (bx, by, br) in ((.50, .45, 22), (.38, .55, 16), (.62, .55, 16), (.50, .28, 15)):
            px, py = P(bx, by)
            d.ellipse([px - br * s, py - br * s, px + br * s, py + br * s], fill=(160, 150, 140))
        d.rectangle([P(.46, .55), P(.54, .80)], fill=(150, 140, 130))
        d.text(P(.06, .06), "5 TONNES", font=F(SANS_B, int(12 * s)), fill=INK)


def tag_pill(d, x, y, label, size=10):
    f = F(SANS_B, size)
    tw = d.textlength(label, font=f)
    d.rounded_rectangle([x, y, x + tw + 8, y + size + 5], 3, fill=TAG[label])
    d.text((x + 4, y + 2), label, font=f, fill="white")
    return tw + 8


def numdot(d, x, y, n, col, r=8):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    d.text((x, y), str(n), font=F(SANS_B, int(r * 1.3)), fill="white", anchor="mm")


def card(d, i, st, box, hero):
    region, place, how, head, body, src, kind, lon, lat = st
    col = REGION[region]
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=CARD, outline=RULE)
    ih = 108 if hero else 64
    # draw the scene on its own canvas so nothing spills past the card
    sw, sh = x1 - x0 - 2, ih - 1
    sub = Image.new("RGB", (sw, sh), CARD)
    scene(ImageDraw.Draw(sub), kind, (0, 0, sw, sh), col)
    d._image.paste(sub, (x0 + 1, y0 + 1))
    y = y0 + ih + 5
    numdot(d, x0 + 10, y + 7, i + 1, col, r=8 if hero else 7)
    d.text((x0 + 22, y + 1), place, font=F(SANS_B, 10 if hero else 9), fill=col)
    if hero:
        tag_pill(d, x1 - 8 - d.textlength(how, font=F(SANS_B, 10)) - 8, y, how)
    y += 17
    hf = F(SERIF_B, 18 if hero else 13)
    y = text_block(d, x0 + 6, y, head, hf, x1 - x0 - 12, INK, 20 if hero else 15, 2)
    bf = F(NARROW, 12 if hero else 11)
    y = text_block(d, x0 + 6, y + 2, body, bf, x1 - x0 - 12, SOFT, 13 if hero else 12, 2)
    sf = F(NARROW, 10 if hero else 9)
    if hero:
        d.text((x0 + 6, y1 - 12), src.upper(), font=sf, fill=(130, 130, 130))
    else:
        tag_pill(d, x0 + 6, y1 - 16, how, size=8)
        d.text((x0 + 62, y1 - 15), src, font=sf, fill=(130, 130, 130))


def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(26, 38, 62))
    def proj(lon, lat):
        return (x0 + (lon + 170) / 360 * (x1 - x0), y0 + (80 - lat) / 140 * (y1 - y0))
    for poly in CONTINENTS:
        d.polygon([proj(lo, la) for lo, la in poly], fill=(70, 88, 118))
    for i, st in enumerate(STORIES):
        px, py = proj(st[7], st[8])
        # nudge pins that would overlap
        if i in (4,):
            px += 10
        if i in (6,):
            px -= 9; py -= 6
        if i in (11,):
            py -= 9
        if i in (5,):
            px -= 8
        numdot(d, px, py, i + 1, REGION[st[0]], r=7)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 10

    # top bar
    d.rectangle([0, 0, W, 24], fill=NAVY)
    d.text((M, 12), "THE WORLD IN ONE DAY", font=F(SANS_B, 13), fill="white", anchor="lm")
    d.text((W - M, 12), f"{len(STORIES) + len(MORE)} STORIES · 6 REGIONS · ALL REPORTED WEDNESDAY 25 NOVEMBER 2026",
           font=F(SANS_B, 11), fill=(200, 210, 230), anchor="rm")

    # masthead
    d.text((W // 2, 66), "Wednesday 25 November 2026", font=F(SERIF_B, 62), fill=INK, anchor="mm")
    d.text((W // 2, 112), "New US tariffs on EU and China · Houthi drones hit at Saudi refinery · Pakistan's first astronaut in orbit",
           font=F(SERIF_I, 16), fill=(150, 30, 30), anchor="mm")
    d.line([(M, 126), (W - M, 126)], fill=INK, width=2)

    # key figures
    fy0, fy1 = 132, 180
    fw = (W - 2 * M) / len(FIGURES)
    for k, (num, label, reg) in enumerate(FIGURES):
        fx = M + k * fw
        d.rectangle([fx + 2, fy0, fx + fw - 2, fy1], fill=CARD, outline=RULE)
        d.rectangle([fx + 2, fy0, fx + fw - 2, fy0 + 3], fill=REGION[reg])
        d.text((fx + 8, fy0 + 5), num, font=F(SERIF_B, 22), fill=INK)
        text_block(d, fx + 8, fy0 + 30, label, F(NARROW, 10), fw - 16, SOFT, 11, 2)

    # region strip
    counts = {}
    for st in STORIES:
        counts[st[0]] = counts.get(st[0], 0) + 1
    for m in MORE:
        counts[m[0]] = counts.get(m[0], 0) + 1
    total = sum(counts.values())
    rx = M
    names = {"AMERICAS": "AMERICAS", "EUROPE": "EUROPE", "MIDEAST": "MIDDLE EAST", "AFRICA": "AFRICA",
             "ASIA": "ASIA", "SPACE": "SPACE"}
    for reg in ("AMERICAS", "EUROPE", "MIDEAST", "AFRICA", "ASIA", "SPACE"):
        rw = (W - 2 * M) * counts[reg] / total
        d.rectangle([rx, 186, rx + rw, 200], fill=REGION[reg])
        lbl = f"{names[reg]} {counts[reg]}"
        if d.textlength(lbl, font=F(SANS_B, 9)) < rw - 4:
            d.text((rx + rw / 2, 193), lbl, font=F(SANS_B, 9), fill="white", anchor="mm")
        rx += rw

    # hero row: stories 1-3
    hy0, hy1 = 206, 420
    hw = (W - 2 * M - 2 * 8) / 3
    for k in range(3):
        bx = M + k * (hw + 8)
        card(d, k, STORIES[k], (int(bx), hy0, int(bx + hw), hy1), hero=True)

    # two rows of five: stories 4-13
    gw = (W - 2 * M - 4 * 6) / 5
    for row in range(2):
        ry0 = 426 + row * 176
        for c in range(5):
            idx = 3 + row * 5 + c
            bx = M + c * (gw + 6)
            card(d, idx, STORIES[idx], (int(bx), ry0, int(bx + gw), ry0 + 170), hero=False)

    # bottom: map + more stories
    by0 = 784
    d.text((M, by0), "WHERE IT HAPPENED — STORIES 1–13", font=F(SANS_B, 11), fill=INK)
    draw_map(d, (M, by0 + 16, M + 300, by0 + 168))
    lx = M + 312
    d.text((lx, by0), "ALSO ON WEDNESDAY 25 NOVEMBER — 16 MORE STORIES", font=F(SANS_B, 11), fill=INK)
    colw = (W - M - lx) / 2
    for k, (reg, where, what) in enumerate(MORE):
        cx0 = lx + (k // 8) * colw
        cy0 = by0 + 20 + (k % 8) * 18.5
        n = 14 + k
        d.rectangle([cx0, cy0, cx0 + 18, cy0 + 14], fill=REGION[reg])
        d.text((cx0 + 9, cy0 + 7), str(n), font=F(SANS_B, 9), fill="white", anchor="mm")
        f_b, f_r = F(NARROW_B, 12), F(NARROW, 12)
        d.text((cx0 + 23, cy0), where, font=f_b, fill=INK)
        d.text((cx0 + 26 + d.textlength(where, font=f_b), cy0), what, font=f_r, fill=INK)

    # date check
    dy = 958
    d.rectangle([M, dy, W - M, dy + 40], fill=(255, 244, 240), outline=(190, 60, 50))
    d.text((M + 6, dy + 4), "DATE CHECK", font=F(SANS_B, 10), fill=(170, 40, 30))
    text_block(d, M + 80, dy + 4,
               "Left out as earlier news: ICJ Myanmar genocide ruling (19 Nov) · Ukraine drone strike on Russian ship in "
               "Libya (22 Nov; officers' deaths and Libya's response on 25 Nov kept) · Houthi strike on Riyadh PIF tower (24 Nov) · "
               "Huawei trade-secrets verdict (24 Nov) · Giuliani Medal of Freedom (24 Nov).",
               F(NARROW, 11), W - 2 * M - 88, INK, 12, 3)

    d.text((M, 1006), "OFFICIAL = authority's own word · REPORTED = press reports · CLAIM = one side's account, unverified",
           font=F(NARROW, 10), fill=SOFT)
    d.text((W - M, 1006), "Sources: AP, BBC, Al Jazeera, France 24, NYT, Democracy Now, Just Security · drawings original",
           font=F(NARROW, 10), fill=SOFT, anchor="ra")

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
