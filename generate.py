#!/usr/bin/env python3
"""Draw the 5 December 2026 broadsheet (1024x1024 PNG) with Pillow.

Original editorial vector-style art only: every scene is drawn from
rectangles, ellipses, polygons and lines. No photographs, no downloads.
Run locally to regenerate entry.png; main.py ships the finished image.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 24                      # page margin
CW = W - 2 * M              # content width: 976

CREAM = (247, 241, 227)
PAPER = (255, 253, 246)
NAVY = (18, 38, 63)
NAVY2 = (27, 58, 92)
RED = (180, 35, 42)
GOLD = (176, 124, 22)
GOLD_L = (222, 184, 96)
TEAL = (23, 107, 107)
INK = (27, 27, 27)
MUTED = (84, 76, 64)
LINE = (205, 192, 162)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w, max_lines):
    """Greedy word wrap; last line is ellipsised if it would overflow."""
    words, lines, cur = s.split(), [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and text_w(draw, last + "…", f) > max_w:
            last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
        lines[-1] = last + "…"
    return lines


def draw_lines(draw, x, y, lines, f, fill, leading):
    for i, line in enumerate(lines):
        draw.text((x, y + i * leading), line, font=f, fill=fill)
    return y + len(lines) * leading


def tracked(draw, x, y, s, f, fill, tracking=2):
    """Draw letter-spaced uppercase label; return end x."""
    for ch in s:
        draw.text((x, y), ch, font=f, fill=fill)
        x += text_w(draw, ch, f) + tracking
    return x - tracking


def tracked_w(draw, s, f, tracking=2):
    return sum(text_w(draw, ch, f) + tracking for ch in s) - tracking


# ---------------------------------------------------------------- scenes
def sky(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    steps = max(1, y1 - y0)
    for i in range(steps):
        t = i / steps
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def person(draw, cx, base, h, colour):
    r = h * 0.16
    draw.ellipse([cx - r, base - h, cx + r, base - h + 2 * r], fill=colour)
    draw.line([(cx, base - h + 2 * r), (cx, base - h * 0.38)],
              fill=colour, width=max(2, int(h * 0.14)))
    draw.line([(cx, base - h * 0.38), (cx - h * 0.18, base)],
              fill=colour, width=max(2, int(h * 0.12)))
    draw.line([(cx, base - h * 0.38), (cx + h * 0.18, base)],
              fill=colour, width=max(2, int(h * 0.12)))


def scene(draw, idx, box):
    """One original mini-scene per card, inside box (x0,y0,x1,y1)."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    gy = y1 - 4  # ground line
    if idx == 1:      # Gambia: marble ballot drums + queue
        sky(draw, box, (250, 214, 150), (252, 240, 205))
        draw.ellipse([x1 - 34, y0 + 3, x1 - 14, y0 + 23], fill=GOLD_L)
        draw.rectangle([x0, gy, x1, y1], fill=(196, 140, 74))
        for i, cx in enumerate((x0 + 52, x0 + 92, x0 + 132)):
            col = (RED, NAVY2, TEAL)[i]
            draw.rectangle([cx - 13, gy - 17, cx + 13, gy], fill=col)
            draw.ellipse([cx - 13, gy - 21, cx + 13, gy - 13], fill=WHITE,
                         outline=col, width=2)
            draw.ellipse([cx - 3, gy - 20, cx + 3, gy - 14], fill=INK)
        for i in range(5):
            person(draw, x0 + 175 + i * 26, gy, 20, NAVY)
    elif idx == 2:    # Reko Diq: arid peaks, headframe, truck
        sky(draw, box, (238, 196, 150), (250, 232, 198))
        draw.polygon([(x0, gy), (x0 + 70, y0 + 4), (x0 + 140, gy)],
                     fill=(150, 104, 66))
        draw.polygon([(x0 + 95, gy), (x0 + 175, y0 + 2), (x0 + 255, gy)],
                     fill=(122, 82, 52))
        draw.polygon([(x0 + 160, y0 + 9), (x0 + 175, y0 + 2),
                      (x0 + 190, y0 + 9), (x0 + 175, y0 + 14)], fill=GOLD_L)
        draw.rectangle([x0, gy, x1, y1], fill=(110, 76, 48))
        hx = x0 + 262
        draw.line([(hx - 12, gy), (hx, y0 + 5), (hx + 12, gy)],
                  fill=INK, width=3)
        draw.line([(hx - 7, gy - 9), (hx + 7, gy - 9)], fill=INK, width=2)
        draw.rectangle([x1 - 34, gy - 11, x1 - 8, gy - 3], fill=RED)
        draw.ellipse([x1 - 31, gy - 5, x1 - 25, gy + 1], fill=INK)
        draw.ellipse([x1 - 15, gy - 5, x1 - 9, gy + 1], fill=INK)
    elif idx == 3:    # Riyadh: skyline, missile arc, intercept burst
        sky(draw, box, (24, 42, 78), (70, 96, 140))
        for i in range(14):
            sx = x0 + 12 + (i * 53) % (w - 24)
            sy = y0 + 3 + (i * 7) % 10
            draw.ellipse([sx, sy, sx + 2, sy + 2], fill=WHITE)
        for bx, bw, bh in ((8, 26, 15), (42, 18, 21), (68, 30, 12),
                           (205, 22, 18), (235, 34, 13), (277, 20, 20)):
            draw.rectangle([x0 + bx, gy - bh, x0 + bx + bw, gy], fill=NAVY)
            for wy in range(gy - bh + 3, gy - 3, 5):
                draw.rectangle([x0 + bx + 4, wy, x0 + bx + 7, wy + 2],
                               fill=GOLD_L)
        pts = []
        for i in range(21):
            t = i / 20
            pts.append((x0 + 105 + t * 78, gy - 4 - math.sin(t * math.pi) * 20))
        draw.line(pts, fill=(255, 170, 90), width=2)
        cx, cy = x0 + 186, y0 + 9
        for a in range(0, 360, 30):
            r = 9 if a % 60 == 0 else 6
            draw.line([(cx, cy),
                       (cx + r * math.cos(math.radians(a)),
                        cy + r * math.sin(math.radians(a)))],
                      fill=GOLD_L, width=2)
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=WHITE)
        draw.rectangle([x0, gy, x1, y1], fill=(14, 26, 44))
    elif idx == 4:    # Ukraine: pylons, dark blocks, one lit window
        sky(draw, box, (96, 116, 140), (196, 204, 214))
        for bx, bw, bh in ((10, 44, 20), (62, 36, 25), (238, 42, 22),
                           (286, 30, 17)):
            draw.rectangle([x0 + bx, gy - bh, x0 + bx + bw, gy],
                           fill=(52, 62, 78))
            for r in range(3):
                for c in range(3):
                    wx = x0 + bx + 5 + c * (bw // 3)
                    wy = gy - bh + 4 + r * 6
                    draw.rectangle([wx, wy, wx + 5, wy + 3], fill=(30, 38, 50))
        draw.rectangle([x0 + 70, gy - 17, x0 + 75, gy - 14], fill=GOLD_L)
        for px in (x0 + 130, x0 + 195):
            draw.line([(px - 9, gy), (px, y0 + 4), (px + 9, gy)],
                      fill=INK, width=2)
            draw.line([(px - 13, y0 + 9), (px + 13, y0 + 9)], fill=INK, width=2)
            draw.line([(px - 6, gy - 8), (px + 6, gy - 8)], fill=INK, width=1)
        draw.arc([x0 + 117, y0 + 2, x0 + 208, y0 + 22], 15, 165, fill=INK,
                 width=1)
        draw.rectangle([x0, gy, x1, y1], fill=(70, 80, 92))
    elif idx == 5:    # Fort Hood: courthouse columns + flag
        sky(draw, box, (176, 198, 224), (232, 238, 246))
        cx = x0 + w // 2
        draw.polygon([(cx - 78, y0 + 9), (cx, y0 + 1), (cx + 78, y0 + 9)],
                     fill=NAVY)
        draw.rectangle([cx - 78, y0 + 9, cx + 78, y0 + 11], fill=NAVY2)
        for i in range(7):
            px = cx - 66 + i * 22
            draw.rectangle([px - 3, y0 + 11, px + 3, gy - 3], fill=WHITE,
                           outline=LINE)
        draw.rectangle([cx - 84, gy - 3, cx + 84, gy], fill=NAVY)
        draw.line([(x0 + 26, gy), (x0 + 26, y0 + 4)], fill=INK, width=2)
        for i in range(4):
            draw.rectangle([x0 + 26, y0 + 4 + i * 3, x0 + 48, y0 + 7 + i * 3],
                           fill=RED if i % 2 == 0 else WHITE)
        draw.rectangle([x0 + 26, y0 + 4, x0 + 35, y0 + 10], fill=NAVY)
        draw.rectangle([x0, gy, x1, y1], fill=(120, 128, 110))
    elif idx == 6:    # Plateau: village roofs under a hard sky
        sky(draw, box, (244, 190, 130), (250, 228, 196))
        draw.ellipse([x0 + 16, y0 + 3, x0 + 36, y0 + 23], fill=(232, 140, 60))
        for hx, hw in ((70, 46), (135, 54), (210, 48), (268, 40)):
            draw.rectangle([x0 + hx, gy - 11, x0 + hx + hw, gy],
                           fill=(214, 186, 146))
            draw.polygon([(x0 + hx - 4, gy - 11), (x0 + hx + hw // 2, gy - 22),
                          (x0 + hx + hw + 4, gy - 11)], fill=(140, 92, 52))
            draw.rectangle([x0 + hx + hw // 2 - 4, gy - 8,
                            x0 + hx + hw // 2 + 4, gy], fill=(90, 60, 36))
        draw.rectangle([x0, gy, x1, y1], fill=(168, 124, 74))
    elif idx == 7:    # SpiceJet: grounded jet on the apron
        sky(draw, box, (150, 196, 230), (226, 240, 248))
        draw.rectangle([x0, gy, x1, y1], fill=(96, 104, 112))
        for i in range(8):
            draw.rectangle([x0 + 10 + i * 38, gy + 1, x0 + 26 + i * 38, gy + 3],
                           fill=WHITE)
        bx, by = x0 + 70, gy - 13
        draw.rounded_rectangle([bx, by, bx + 175, by + 11], 5, fill=WHITE,
                               outline=NAVY2, width=2)
        draw.polygon([(bx + 168, by + 2), (bx + 196, by + 8), (bx + 168, by + 10)],
                     fill=WHITE, outline=NAVY2)
        draw.polygon([(bx + 4, by + 1), (bx - 12, by - 11), (bx + 16, by + 1)],
                     fill=RED)
        draw.polygon([(bx + 78, by + 9), (bx + 58, gy - 1), (bx + 92, by + 9)],
                     fill=NAVY2)
        for i in range(9):
            wx = bx + 22 + i * 15
            draw.ellipse([wx, by + 3, wx + 5, by + 7], fill=NAVY2)
        draw.line([(bx + 30, by + 11), (bx + 30, gy)], fill=INK, width=2)
        draw.line([(bx + 140, by + 11), (bx + 140, gy)], fill=INK, width=2)
        draw.ellipse([bx + 26, gy - 4, bx + 34, gy + 2], fill=INK)
        draw.ellipse([bx + 136, gy - 4, bx + 144, gy + 2], fill=INK)
    elif idx == 8:    # Doha Forum: arch, dome, flags
        sky(draw, box, (240, 220, 180), (250, 242, 220))
        cx = x0 + w // 2
        draw.pieslice([cx - 34, y0 + 1, cx + 34, y0 + 35], 180, 360, fill=TEAL)
        draw.rectangle([cx - 2, y0, cx + 2, y0 + 6], fill=GOLD)
        draw.ellipse([cx - 3, y0, cx + 3, y0 + 6], fill=GOLD)
        draw.rectangle([cx - 90, gy - 12, cx + 90, gy], fill=(226, 210, 176))
        for i in range(5):
            ax = cx - 72 + i * 36
            draw.pieslice([ax - 10, gy - 12, ax + 10, gy + 4], 180, 360,
                          fill=NAVY)
            draw.rectangle([ax - 10, gy - 4, ax + 10, gy], fill=NAVY)
        for fx, col in ((x0 + 30, RED), (x0 + 58, TEAL),
                        (x1 - 58, NAVY2), (x1 - 30, GOLD)):
            draw.line([(fx, gy), (fx, y0 + 6)], fill=INK, width=2)
            draw.polygon([(fx, y0 + 6), (fx + 16, y0 + 10), (fx, y0 + 14)],
                         fill=col)
        draw.rectangle([x0, gy, x1, y1], fill=(196, 172, 128))
    elif idx == 9:    # MI6 / AI: watchful eye over a circuit
        sky(draw, box, (16, 34, 56), (34, 64, 96))
        cx, cy = x0 + w // 2, y0 + h // 2
        almond = []
        for i in range(25):
            t = i / 24
            almond.append((cx - 62 + t * 124,
                           cy - math.sin(t * math.pi) * 11))
        for i in range(24, -1, -1):
            t = i / 24
            almond.append((cx - 62 + t * 124,
                           cy + math.sin(t * math.pi) * 11))
        draw.polygon(almond, outline=GOLD_L, width=3)
        draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=WHITE,
                     width=3)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
        for nx, ny in ((40, 8), (86, 22), (222, 8), (266, 22), (60, 24),
                       (248, 6)):
            px, py = x0 + nx, y0 + ny
            draw.line([(px, py), (cx + (px - cx) // 2, py)], fill=TEAL, width=1)
            draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=GOLD_L)
    elif idx == 10:   # Markets: falling chart, coin
        sky(draw, box, (244, 238, 224), (250, 246, 234))
        for gy2 in (y0 + 7, y0 + 15, y0 + 23):
            draw.line([(x0 + 8, gy2), (x1 - 52, gy2)], fill=LINE, width=1)
        pts = [(x0 + 12, y0 + 6), (x0 + 52, y0 + 10), (x0 + 88, y0 + 8),
               (x0 + 124, y0 + 16), (x0 + 158, y0 + 14), (x0 + 192, y0 + 24),
               (x0 + 226, y0 + 20), (x0 + 252, y0 + 18)]
        draw.line(pts, fill=RED, width=3)
        for px, py in pts:
            draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=NAVY)
        cx, cy = x1 - 26, y0 + h // 2
        draw.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=GOLD_L,
                     outline=GOLD, width=3)
        f = font(SANS_B, 15)
        s = "₿"
        draw.text((cx - text_w(draw, s, f) / 2, cy - 10), s, font=f, fill=NAVY)
    elif idx == 11:   # Fujian: tunnel mouth, smoke
        sky(draw, box, (120, 140, 128), (196, 204, 196))
        draw.polygon([(x0, gy), (x0 + 60, y0 + 2), (x1 - 60, y0 + 2),
                      (x1, gy)], fill=(86, 104, 84))
        cx = x0 + w // 2
        draw.pieslice([cx - 52, y0 + 4, cx + 52, gy + 22], 180, 360, fill=INK)
        draw.rectangle([cx - 52, gy - 9, cx + 52, gy], fill=INK)
        draw.arc([cx - 58, y0 + 1, cx + 58, gy + 25], 180, 360, fill=WHITE,
                 width=3)
        draw.rectangle([cx - 26, gy - 10, cx + 8, gy - 2], fill=(200, 200, 204))
        draw.rectangle([cx + 8, gy - 8, cx + 24, gy - 2], fill=RED)
        for i, (sx, sy, r) in enumerate(((cx - 30, y0 + 8, 7), (cx - 12, y0 + 5, 9),
                                         (cx + 8, y0 + 7, 7))):
            draw.ellipse([sx - r, sy - r // 2, sx + r, sy + r // 2],
                         fill=(90, 90, 96))
        draw.rectangle([x0, gy, x1, y1], fill=(70, 78, 70))
    else:             # Bolivia: blocked highway, barrels, truck
        sky(draw, box, (168, 204, 232), (234, 242, 248))
        draw.polygon([(x0, gy), (x0 + 80, y0 + 6), (x0 + 160, gy)],
                     fill=(150, 130, 110))
        draw.polygon([(x0 + 130, gy), (x0 + 215, y0 + 3), (x1, gy)],
                     fill=(128, 108, 92))
        draw.rectangle([x0, gy, x1, y1], fill=(80, 84, 88))
        for i in range(7):
            draw.rectangle([x0 + 8 + i * 44, gy + 1, x0 + 26 + i * 44, gy + 3],
                           fill=GOLD_L)
        draw.rectangle([x0 + 36, gy - 16, x0 + 96, gy - 3], fill=TEAL)
        draw.rectangle([x0 + 96, gy - 12, x0 + 116, gy - 3], fill=NAVY2)
        draw.ellipse([x0 + 46, gy - 6, x0 + 56, gy + 2], fill=INK)
        draw.ellipse([x0 + 98, gy - 6, x0 + 108, gy + 2], fill=INK)
        for bx in (x0 + 150, x0 + 178, x0 + 206, x0 + 234):
            draw.rectangle([bx, gy - 13, bx + 15, gy], fill=RED)
            draw.rectangle([bx, gy - 9, bx + 15, gy - 6], fill=WHITE)
        draw.line([(x0 + 144, gy - 15), (x0 + 256, gy - 15)], fill=INK, width=2)


# ---------------------------------------------------------------- content
# (kicker, headline, summary, why-or-None, source, badge)
CARDS = [
    ("GAMBIA · ELECTION", "Barrow seeks third term as Gambians vote",
     "1.1m registered voters, 7 candidates, marble drums; polls "
     "08:00–17:00 GMT. Darboe and Bensouda lead the challenge.",
     "Why it matters: term limits, blackouts, costs, migration.",
     "IEC · Reuters · Al Jazeera", "TODAY"),
    ("PAKISTAN · SECURITY", "Hostages held after Reko Diq mine attack",
     "Militants storm the Barrick camp: 5 killed, about 24 hostages "
     "incl. foreigners; 950+ secured, rescue under way.",
     "Why it matters: huge copper-gold deposit; investment risk.",
     "Reuters · Barrick", "CONFIRMED"),
    ("SAUDI ARABIA · DEFENCE", "Houthi missile downed over Riyadh",
     "The coalition intercepts a ballistic missile early Saturday; "
     "civil defence alerts Riyadh, then says the danger has passed.",
     "Why it matters: the regional war again reaches the Saudi capital.",
     "Reuters · Coalition", "CONFIRMED"),
    ("UKRAINE · WAR & ENERGY", "All-day power cuts as strikes kill eight",
     "Ukrenergo runs hourly outages; attacks reported 8 dead, 59 injured "
     "in a day. Zaporizhzhia plant's 28th blackout; 330kV repair truce floated.",
     None, "Ukrenergo · IAEA · Reuters", "OFFICIAL"),
    ("UNITED STATES · JUSTICE", "Fort Hood firing squad set for 1pm CT",
     "Courts refuse to halt Nidal Hasan's execution — the first US "
     "military execution since 1961. His 2009 shooting killed 13.",
     None, "Reuters · CNN", "TODAY"),
    ("NIGERIA · SECURITY", "At least 30 reported killed in Plateau attacks",
     "Armed men hit villages Thu–Fri, burning houses and churches. A "
     "youth group and state government report the toll Saturday; police "
     "confirm deaths and reinforcements.",
     None, "Reuters", "REPORTED"),
    ("INDIA · AVIATION", "SpiceJet halts scheduled flights Dec 5–10",
     "Charters continue while fuel costs, more than doubled amid the "
     "West Asia crisis, ground the schedule. Planned resume Dec 11.",
     None, "PTI · Reuters", "OFFICIAL"),
    ("QATAR · DIPLOMACY", "Doha Forum opens under “Global Trust”",
     "Guterres, Banga, Steinmeier and Gulf leaders attend. Lavrov "
     "rejects Ukraine in NATO, says Moscow judges Washington by actions.",
     None, "QNA · Reuters", "OFFICIAL"),
    ("UNITED KINGDOM · INTELLIGENCE", "MI6 chief warns of AI peril in Doha",
     "Metreweli cites 1.6m Russian casualties, 50k a month, a conflict "
     "not inexorable — and says AI needs guardrails.",
     None, "Reuters", "OFFICIAL"),
    ("MARKETS · CRYPTO", "Bitcoin steadies near $44k after $41,666 low",
     "Liquidations reach about $3.6bn in 24 hours as ETF outflows "
     "deepen the selloff; the low is first reported Saturday.",
     None, "CoinGlass · CoinMarketCap", "CONFIRMED"),
    ("CHINA · DISASTER", "26 die in Fujian tunnel fire",
     "A truck blaze late Friday traps vehicles in the Jikeng Tunnel; "
     "CCTV and Xinhua report the toll Saturday. The driver is detained.",
     None, "CCTV · Xinhua · Reuters", "CONFIRMED"),
    ("BOLIVIA · UNREST", "Diesel strike reaches day six",
     "Transport unions keep blockades up on Saturday after the subsidy "
     "and price shock; dialogue stalls, the army guards services.",
     None, "Reuters · Al Jazeera", "CONFIRMED"),
]

NUMBERS = [
    ("1.1M+", "Gambia voters\nregistered", "1"),
    ("~24", "Reko Diq hostages\nheld", "2"),
    ("30+", "Nigeria deaths\nreported", "6"),
    ("65 yrs", "since a US military\nexecution", "5"),
    ("$41,666", "Bitcoin intraday\nlow", "10"),
    ("26", "Fujian tunnel\ndeaths", "11"),
]

TIMELINE = [
    ("00:29", "Riyadh missile"), ("08:00", "Gambia polls open"),
    ("12:30", "Chelsea–Liverpool"), ("14:00", "Abu Dhabi F1 qualifying"),
    ("17:00", "Gambia polls close"), ("19:00", "Fort Hood 1pm CT"),
    ("19:48", "NROL-132 window"),
]

ALSO = [
    ("OCEANIA", "Sydney heatwave day two, high fire danger", "Reuters/BoM"),
    ("S. AFRICA", "KwaZulu-Natal gales and hail damage the coast", "SAWS"),
    ("VENEZUELA", "González–Machado rally at Guanare", "AP"),
    ("ITALY", "Meloni keynote, Rome Atreju 18:00 CET", "ANSA"),
    ("EUROPE · FOOTBALL", "16 UEFA sides in 2027 WWC deciders", "UEFA"),
    ("INDIA", "Modi and Shah lead DGP-IGP summit, Tirupati", "PIB"),
    ("UAE", "Mitsotakis opens Gulf tour in Abu Dhabi", "To Vima"),
    ("SPACE", "SpaceX NROL-132 window 19:48 UTC, Vandenberg", "SpaceX"),
    ("F1", "Norris fastest in Abu Dhabi final practice, 1:24.902", "Reuters"),
    ("ENGLAND", "Chelsea host Liverpool, 12:30 GMT", "Premier League"),
    ("JAPAN · JUDO", "Tokyo Grand Slam opens", "IJF"),
    ("CONCACAF", "Jamaica–Canada final in Houston", "CONCACAF"),
    ("CAF", "Orlando Pirates host RS Berkane", "CAF"),
    ("CHESS", "Geneva: Sindarov leads Gukesh 5.5–3.5", "FIDE"),
    ("NEW ZEALAND", "Fire risk as the east hits 32°C in west gales", "1News"),
    ("WORLD", "World Soil Day targets compaction", "UN FAO"),
    ("THAILAND", "National Day honours the late King Bhumibol", "Official"),
    ("CALENDAR", "First full day of Hanukkah", "Calendar"),
    ("JAPAN", "Tokyo eyes ¥18.8bn household aid", "Nikkei"),
]

BADGE_COLOURS = {"CONFIRMED": TEAL, "OFFICIAL": NAVY2,
                 "TODAY": RED, "REPORTED": (150, 96, 10)}


def header(draw):
    # Navy masthead bar
    draw.rectangle([0, 0, W, 28], fill=NAVY)
    draw.rectangle([0, 28, W, 31], fill=RED)
    f = font(SANS_B, 14)
    tracked(draw, M, 6, "THE WORLD IN ONE DAY", f, WHITE, 3)
    right = "31 SOURCED STORIES · 6 CONTINENTS · ALL 5 DEC 2026"
    f2 = font(SANS_B, 12)
    draw.text((W - M - text_w(draw, right, f2), 7), right, font=f2,
              fill=GOLD_L)
    # Date headline
    title = "Saturday 5 December 2026"
    ft = font(SERIF_B, 48)
    draw.text((M - 2, 33), title, font=ft, fill=NAVY)
    tw = text_w(draw, title, ft)
    # Edition slug at right of the title, aligned to its baseline zone
    fe = font(SANS_B, 11)
    for i, line in enumerate(("No. 38 — WORLD EDITION", "EVERY STORY DATED",
                              "EVERY CLAIM SOURCED")):
        draw.text((W - M - text_w(draw, line, fe), 40 + i * 14), line,
                  font=fe, fill=RED if i == 0 else MUTED)
    draw.line([(M + tw + 14, 46), (W - M - 176, 52)], fill=LINE, width=1)
    draw.line([(M + tw + 14, 78), (W - M - 176, 88)], fill=LINE, width=1)
    # Standfirst
    stand = ("Gambia votes on a third term · hostages held at Reko Diq · "
             "a missile over Riyadh · Ukraine cuts power all day.")
    fs = font(SERIF, 15)
    lines = wrap(draw, stand, fs, CW, 1)
    draw_lines(draw, M, 84, lines, fs, INK, 18)
    return 104


def timeline(draw, y):
    h = 30
    draw.rounded_rectangle([M, y, M + CW, y + h], 4, fill=NAVY)
    fl = font(SANS_B, 10)
    tracked(draw, M + 12, y + 9, "TIMELINE · UTC", fl, GOLD_L, 2)
    x = M + 132
    ft, fe = font(SANS_B, 11), font(SANS, 11)
    # Two rows of timed entries, hand-balanced
    rows = [TIMELINE[:4], TIMELINE[4:]]
    for r, row in enumerate(rows):
        cx = x
        for time_s, event in row:
            draw.text((cx, y + 3 + r * 14), time_s, font=ft, fill=GOLD_L)
            cx += text_w(draw, time_s, ft) + 5
            draw.text((cx, y + 3 + r * 14), event, font=fe, fill=WHITE)
            cx += text_w(draw, event, fe) + 16
            if event != row[-1][1]:
                draw.text((cx - 11, y + 3 + r * 14), "·", font=fe, fill=GOLD_L)
    return y + h


def numbers(draw, y):
    h = 34
    gap = 6
    bw = (CW - 5 * gap) / 6
    fl = font(SANS_B, 9)
    draw.text((M, y), "IN NUMBERS", font=fl, fill=RED)
    y += 11
    fnum, flab, fsup = font(SERIF_B, 18), font(SANS, 9), font(SANS_B, 9)
    for i, (num, label, card) in enumerate(NUMBERS):
        x = M + i * (bw + gap)
        draw.rounded_rectangle([x, y, x + bw, y + h], 4, fill=PAPER,
                               outline=LINE, width=1)
        draw.rectangle([x, y, x + 4, y + h], fill=RED if i % 2 == 0 else GOLD)
        draw.text((x + 10, y + 3), num, font=fnum, fill=NAVY)
        nw = text_w(draw, num, fnum)
        draw.text((x + 12 + nw, y + 4), card, font=fsup, fill=RED)
        # Label sits under the number on one tight row inside the box.
        lab = " ".join(label.split("\n"))
        lines = wrap(draw, lab, flab, bw - 16, 1)
        draw.text((x + 10, y + 23), lines[0], font=flab, fill=MUTED)
    return y + h


def card(draw, idx, x, y, w, h):
    kicker, headline, summary, why, source, badge = CARDS[idx - 1]
    draw.rounded_rectangle([x, y, x + w, y + h], 5, fill=PAPER,
                           outline=LINE, width=1)
    pad = 6
    scene_h = 28
    scene(draw, idx, (x + pad, y + pad, x + w - pad, y + pad + scene_h))
    # Number disc over the scene's top-left
    r = 11
    cx, cy = x + pad + r, y + pad + r
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
                 outline=WHITE, width=2)
    fn = font(SANS_B, 12)
    s = str(idx)
    draw.text((cx - text_w(draw, s, fn) / 2, cy - 8), s, font=fn, fill=WHITE)
    ty = y + pad + scene_h + 3
    fk = font(SANS_B, 9)
    tracked(draw, x + pad, ty, kicker, fk, RED, 1)
    ty += 11
    fh = font(SERIF_B, 15)
    hlines = wrap(draw, headline, fh, w - 2 * pad, 2)
    draw_lines(draw, x + pad, ty, hlines, fh, NAVY, 16)
    ty += 2 * 16 + 1          # fixed slot keeps the grid shared
    fb = font(SANS, 10)
    max_body = 2 if why else 3
    blines = wrap(draw, summary, fb, w - 2 * pad, max_body)
    draw_lines(draw, x + pad, ty, blines, fb, INK, 11.5)
    if why:
        fw = font(SANS, 9)
        wlines = wrap(draw, why, fw, w - 2 * pad, 2)
        # gold rule + why block pinned above the source row
        wy = y + h - 24 - len(wlines) * 11
        draw.rectangle([x + pad, wy + 1, x + pad + 3, wy + len(wlines) * 11],
                       fill=GOLD)
        for i, line in enumerate(wlines):
            draw.text((x + pad + 8, wy + i * 11), line, font=fw,
                      fill=(96, 70, 20))
    # Source + badge row, pinned to the card foot
    fy = y + h - 19
    draw.line([(x + pad, fy - 3), (x + w - pad, fy - 3)], fill=LINE, width=1)
    fs = font(SANS, 9)
    draw.text((x + pad, fy + 1), source, font=fs, fill=MUTED)
    fbd = font(SANS_B, 8)
    bw = text_w(draw, badge, fbd) + 12
    bx = x + w - pad - bw
    draw.rounded_rectangle([bx, fy, bx + bw, fy + 13], 3,
                           fill=BADGE_COLOURS[badge])
    draw.text((bx + 6, fy + 2), badge, font=fbd, fill=WHITE)


def world_map(draw, x, y, w, h):
    """Stylised continents with numbered pins 1-12."""
    draw.rounded_rectangle([x, y, x + w, y + h], 5, fill=(222, 233, 238),
                           outline=LINE, width=1)
    # Faint graticule behind the continents
    for gx in range(1, 6):
        draw.line([(x + gx * w / 6, y + 4), (x + gx * w / 6, y + h - 20)],
                  fill=(202, 218, 226), width=1)
    for gy in range(1, 4):
        draw.line([(x + 4, y + gy * (h - 20) / 4),
                   (x + w - 4, y + gy * (h - 20) / 4)],
                  fill=(202, 218, 226), width=1)
    # (polygon in unit space, colour) — simplified but recognisable shapes;
    # y is scaled over the map area above the caption strip.
    land = (148, 174, 138)
    land2 = (198, 184, 130)
    polys = [
        # North America: Alaska, Canada, USA, Mexico
        ([(.02, .26), (.06, .15), (.14, .08), (.23, .07), (.28, .13),
          (.26, .20), (.29, .26), (.25, .32), (.22, .30), (.20, .38),
          (.16, .44), (.13, .40), (.10, .34), (.05, .32)], land),
        # South America
        ([(.17, .50), (.23, .47), (.28, .53), (.27, .63), (.23, .80),
          (.20, .92), (.18, .78), (.16, .62)], land2),
        # Europe
        ([(.44, .24), (.46, .15), (.51, .11), (.55, .15), (.54, .22),
          (.56, .27), (.52, .30), (.49, .27), (.46, .30), (.44, .28)], land2),
        # Africa
        ([(.43, .36), (.50, .33), (.56, .36), (.58, .44), (.55, .52),
          (.54, .68), (.51, .82), (.48, .70), (.45, .56), (.42, .46)], land),
        # Asia: Siberia to Arabia, India, SE Asia, China coast
        ([(.56, .16), (.68, .08), (.82, .09), (.90, .16), (.88, .26),
          (.82, .30), (.84, .38), (.79, .44), (.76, .38), (.74, .50),
          (.71, .40), (.68, .50), (.66, .40), (.62, .46), (.59, .40),
          (.57, .30), (.55, .22)], land2),
        # Oceania: Australia
        ([(.80, .64), (.88, .60), (.93, .66), (.92, .76), (.86, .82),
          (.81, .76), (.79, .69)], land),
    ]
    mh = h - 20
    for poly, col in polys:
        draw.polygon([(x + px * w, y + py * mh) for px, py in poly], fill=col,
                     outline=(104, 126, 98))
    # New Zealand, two small islands
    draw.line([(x + .955 * w, y + .80 * mh), (x + .97 * w, y + .88 * mh)],
              fill=land, width=3)
    pins = {1: (.435, .45), 2: (.66, .36), 3: (.60, .39), 4: (.545, .24),
            5: (.165, .36), 6: (.465, .52), 7: (.685, .43), 8: (.615, .44),
            9: (.465, .20), 10: (.25, .29), 11: (.80, .40), 12: (.205, .68)}
    pins = {n: (px, py * mh / h) for n, (px, py) in pins.items()}
    fp = font(SANS_B, 8)
    for n, (px, py) in pins.items():
        cx, cy = x + px * w, y + py * h
        r = 8
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
                     outline=WHITE, width=1)
        s = str(n)
        draw.text((cx - text_w(draw, s, fp) / 2, cy - 6), s, font=fp,
                  fill=WHITE)
    fc = font(SANS_B, 9)
    cap = "PINS 1–12 · ALL 6 INHABITED CONTINENTS"
    draw.text((x + (w - text_w(draw, cap, fc)) / 2, y + h - 16), cap,
              font=fc, fill=NAVY)


def also_on(draw, x, y, w, h):
    draw.rounded_rectangle([x, y, x + w, y + h], 5, fill=PAPER,
                           outline=LINE, width=1)
    fh = font(SANS_B, 11)
    tracked(draw, x + 12, y + 7, "ALSO ON SATURDAY 5 DECEMBER · 19 MORE",
            fh, NAVY, 1)
    draw.line([(x + 12, y + 24), (x + w - 12, y + 24)], fill=RED, width=2)
    col_w = (w - 36) / 2
    fk, fb, fsrc = font(SANS_B, 8), font(SANS, 9), font(SANS, 8)
    rows = 10
    row_h = (h - 30) / rows
    for i, (region, line, source) in enumerate(ALSO):
        col, row = divmod(i, rows)
        cx = x + 12 + col * (col_w + 12)
        cy = y + 28 + row * row_h
        draw.text((cx, cy), region, font=fk, fill=RED)
        kw = text_w(draw, region, fk) + 5
        suffix = " — " + source
        avail = col_w - kw - text_w(draw, suffix, fsrc)
        text = line
        while text and text_w(draw, text, fb) > avail:
            text = text.rsplit(" ", 1)[0] if " " in text else text[:-1]
        if text != line:
            text = text.rstrip(" ,") + "…"
        draw.text((cx + kw, cy - 1), text, font=fb, fill=INK)
        draw.text((cx + kw + text_w(draw, text, fb), cy), suffix,
                  font=fsrc, fill=MUTED)
        if row < rows - 1:
            draw.line([(cx, cy + row_h - 2), (cx + col_w, cy + row_h - 2)],
                      fill=(232, 224, 204), width=1)


def footer(draw, y):
    # Date-check strip
    h = 30
    draw.rounded_rectangle([M, y, M + CW, y + h], 4, fill=(240, 232, 214),
                           outline=LINE, width=1)
    fl = font(SANS_B, 9)
    tracked(draw, M + 12, y + 9, "DATE CHECK", fl, RED, 2)
    fb = font(SANS, 10)
    note = ("Not 5 Dec, left out: F-16 Hormuz crash 4 Dec · Kim in China "
            "1–3 Dec · Madagascar ex-president warrant 4 Dec · Trump on "
            "Putin/G20 4 Dec · Lebanon grenade 4 Dec · Sarov blast 4 Dec.")
    lines = wrap(draw, note, fb, CW - 116, 2)
    draw_lines(draw, M + 104, y + 3, lines, fb, INK, 12.5)
    y += h + 6
    # Legend + colophon
    legend = [("CONFIRMED", "2+ outlets"), ("OFFICIAL", "court/agency/data"),
              ("TODAY", "scheduled 5 Dec"), ("REPORTED", "attributed toll/claim")]
    fl2, fd = font(SANS_B, 8), font(SANS, 9)
    x = M
    for badge, meaning in legend:
        bw = text_w(draw, badge, fl2) + 10
        draw.rounded_rectangle([x, y, x + bw, y + 13], 3,
                               fill=BADGE_COLOURS[badge])
        draw.text((x + 5, y + 2), badge, font=fl2, fill=WHITE)
        x += bw + 5
        draw.text((x, y + 1), meaning, font=fd, fill=MUTED)
        x += text_w(draw, meaning, fd) + 16
    colophon = "Original editorial vector art — not photographs."
    draw.text((W - M - text_w(draw, colophon, fd), y + 1), colophon,
              font=fd, fill=MUTED)
    return y + 16


def main():
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)
    y = header(draw)
    y = timeline(draw, y + 2) + 6
    y = numbers(draw, y) + 8
    # 12 cards, 3 columns x 4 rows, one shared grid
    gap = 8
    card_w = (CW - 2 * gap) / 3
    card_h = 140
    for i in range(12):
        col, row = i % 3, i // 3
        card(draw, i + 1, M + col * (card_w + gap),
             y + row * (card_h + gap), card_w, card_h)
    y += 4 * card_h + 3 * gap + 8
    # Map + also-on row
    bottom_h = 164
    map_w = card_w
    world_map(draw, M, y, map_w, bottom_h)
    also_on(draw, M + map_w + gap, y, CW - map_w - gap, bottom_h)
    y += bottom_h + 6
    y = footer(draw, y)
    draw.rectangle([0, H - 6, W, H], fill=GOLD)  # closing foot rule
    assert y <= H - 8, f"layout overflows page: ends at {y}"
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {img.size} ends y={y}")


if __name__ == "__main__":
    main()
