#!/usr/bin/env python3
"""news-image-20261206 v3 — Sunday 6 December 2026, one-page newspaper
front page, 1024x1024. Drawn by hand with PIL + DejaVu: no photos, no
copied image, no network, no clock. Deterministic: two runs produce
byte-identical entry.png.

34 dated stories, 12 regions, 14 drawn scenes (4 heroes + 10 pictured),
pin map + Middle East inset, ALSO list, region bar, UTC timeline,
DATE CHECK + HOW SURE legend, source per story.
Sri Lanka 355 is NEVER used. Every number traces to a named source.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

FD = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SERIF_I = lambda s: font("DejaVuSerif.ttf", s)  # no serif italic on disk
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)

# palette
NAVY = (13, 27, 62)
NAVY2 = (20, 42, 92)
GOLD = (201, 162, 39)
GOLD_L = (232, 203, 110)
RED = (166, 25, 46)
RED_D = (140, 18, 36)
PAPER = (247, 243, 232)
PAPER2 = (238, 232, 216)
INK = (24, 24, 28)
GREY = (90, 88, 84)
LINE = (180, 172, 152)
WHITE = (255, 255, 255)
CREAM = (252, 249, 240)

BADGE = {
    "OFFICIAL": (27, 58, 107),
    "CONFIRMED": (30, 125, 50),
    "REPORTED": (178, 106, 0),
    "CLAIM": (176, 30, 40),
    "TODAY": (91, 45, 142),
    "COUNTING": (0, 110, 110),
    "DEADLINE": (91, 45, 142),
}

EDITION = "EVENING EDITION · 13:30 UTC"


def vgrad(d, box, c1, c2):
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    for i in range(h):
        t = i / (h - 1)
        c = tuple(int(c1[j] + (c2[j] - c1[j]) * t) for j in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_lines(d, x, y, lines, fnt, fill, leading=None, align="left", box_w=None):
    lh = leading or int(fnt.size * 1.28)
    for ln in lines:
        if align == "center" and box_w is not None:
            d.text((x + (box_w - fnt.getlength(ln)) / 2, y), ln, font=fnt, fill=fill)
        else:
            d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def chip(d, x, y, num, s=15):
    """red number chip, top-left of a scene"""
    d.ellipse([x, y, x + s * 2, y + s * 2], fill=RED, outline=WHITE, width=2)
    t = str(num)
    f = SANS_B(13 if len(t) < 2 else 11)
    d.text((x + s - f.getlength(t) / 2, y + s - 7), t, font=f, fill=WHITE)


def badge(d, x, y, label):
    f = SANS_B(9)
    w = f.getlength(label) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], radius=3, fill=BADGE[label])
    d.text((x + 5, y + 2), label, font=f, fill=WHITE)
    return w


def flame(d, cx, by, s):
    d.polygon([(cx - s * 0.55, by), (cx - s * 0.30, by - s * 0.95),
               (cx, by - s * 1.55), (cx + s * 0.30, by - s * 0.95),
               (cx + s * 0.55, by)], fill=(230, 110, 20))
    d.ellipse([cx - s * 0.30, by - s * 0.80, cx + s * 0.30, by - s * 0.08],
              fill=(245, 190, 40))
    d.ellipse([cx - s * 0.14, by - s * 0.48, cx + s * 0.14, by - s * 0.05],
              fill=(255, 240, 180))


def smoke(d, cx, cy, r, col=(120, 120, 125)):
    for dx, dy, rr in [(-r * 0.7, r * 0.3, r * 0.55), (0, 0, r * 0.7),
                       (r * 0.65, r * 0.25, r * 0.5), (-r * 0.2, -r * 0.7, r * 0.55),
                       (r * 0.45, -r * 0.6, r * 0.45)]:
        d.ellipse([cx + dx - rr, cy + dy - rr, cx + dx + rr, cy + dy + rr],
                  fill=col)


def cloud(d, x, y, s, col=(235, 235, 230)):
    for dx, dy, r in [(0, 0, s * 0.5), (s * 0.5, s * 0.08, s * 0.42),
                      (s * 1.0, 0, s * 0.45), (s * 0.45, -s * 0.28, s * 0.4)]:
        d.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=col)


def tanker(d, x, y, w, h, hull=(40, 40, 48), deck=(90, 30, 30), burning=True):
    """oil tanker side view inside box x,y,w,h (waterline at y+h)"""
    hy = y + h * 0.62
    d.polygon([(x, hy), (x + w, hy), (x + w * 0.94, y + h),
               (x + w * 0.06, y + h)], fill=hull)
    d.rectangle([x + w * 0.04, hy - h * 0.10, x + w * 0.96, hy], fill=deck)
    d.rectangle([x + w * 0.68, hy - h * 0.42, x + w * 0.84, hy - h * 0.10],
                fill=(220, 220, 210))
    for i in range(3):
        d.rectangle([x + w * (0.70 + i * 0.05), hy - h * 0.36,
                     x + w * (0.73 + i * 0.05), hy - h * 0.18], fill=(30, 60, 90))
    d.rectangle([x + w * 0.16, hy - h * 0.34, x + w * 0.24, hy - h * 0.10],
                fill=(200, 60, 40))
    d.line([(x + w * 0.20, hy - h * 0.34), (x + w * 0.20, hy - h * 0.52)],
           fill=(60, 60, 60), width=2)
    if burning:
        flame(d, x + w * 0.38, hy - h * 0.08, h * 0.21)
        flame(d, x + w * 0.55, hy - h * 0.08, h * 0.16)
        smoke(d, x + w * 0.42, hy - h * 0.55, h * 0.13, (105, 105, 110))
    # waterline reflection
    for i in range(4):
        d.line([(x + w * (0.08 + i * 0.2), y + h - 3 - i),
                (x + w * (0.24 + i * 0.2), y + h - 3 - i)],
               fill=(120, 150, 190), width=2)


# ---------------------------------------------------------------- heroes
def scene_hormuz(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (16, 22, 48), (38, 62, 110))
    for sx, sy in [(18, 12), (60, 26), (120, 10), (200, 22), (160, 34), (90, 40)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(220, 220, 200))
    d.ellipse([x + w - 42, y + 8, x + w - 14, y + 36], fill=(235, 230, 200))
    d.ellipse([x + w - 36, y + 12, x + w - 20, y + 32], fill=(210, 205, 180))
    sea_y = y + h * 0.66
    d.rectangle([x, sea_y, x + w, y + h], fill=(14, 34, 66))
    for i in range(6):
        d.line([(x + 8 + i * 38, sea_y + 8 + (i % 3) * 7),
                (x + 34 + i * 38, sea_y + 8 + (i % 3) * 7)],
               fill=(70, 110, 160), width=2)
    tanker(d, x + 8, sea_y - h * 0.42, w * 0.62, h * 0.42)
    tanker(d, x + w * 0.58, sea_y - h * 0.34, w * 0.40, h * 0.34,
           hull=(52, 44, 40), deck=(70, 70, 66))
    # coast labels
    d.text((x + 6, sea_y - 52), "IRAN", font=SANS_B(9), fill=(200, 205, 215))
    d.text((x + w - 40, sea_y - 52), "OMAN", font=SANS_B(9), fill=(200, 205, 215))
    for i in range(8):
        d.line([(x + 8 + i * 30, sea_y + 8 + (i % 3) * 7),
                (x + 30 + i * 30, sea_y + 8 + (i % 3) * 7)],
               fill=(70, 110, 160), width=2)
    d.rectangle([x, y + h - 4, x + w, y + h], fill=(10, 24, 48))


def scene_knesset(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (150, 190, 225), (214, 226, 238))
    cloud(d, x + 12, y + 12, 16)
    cloud(d, x + w - 70, y + 22, 13)
    gy = y + h * 0.78
    d.rectangle([x, gy, x + w, y + h], fill=(122, 158, 92))
    # Knesset building
    bx, bw = x + w * 0.14, w * 0.72
    by = gy - h * 0.52
    d.rectangle([bx, by, bx + bw, gy], fill=(226, 210, 178))
    d.rectangle([bx, by - h * 0.10, bx + bw, by], fill=(210, 192, 158))
    d.pieslice([bx + bw * 0.32, by - h * 0.22, bx + bw * 0.68, by + h * 0.06],
               180, 360, fill=(200, 180, 142))
    for i in range(7):
        cx = bx + bw * (0.08 + i * 0.14)
        d.rectangle([cx, by + h * 0.08, cx + bw * 0.055, gy - h * 0.02],
                    fill=(244, 234, 208))
    d.rectangle([bx + bw * 0.44, gy - h * 0.16, bx + bw * 0.56, gy],
                fill=(90, 60, 40))
    # Israeli flag on pole
    px = bx + bw * 0.90
    d.line([(px, by - h * 0.22), (px, by)], fill=(80, 80, 80), width=2)
    d.rectangle([px, by - h * 0.22, px + w * 0.13, by - h * 0.08], fill=WHITE)
    d.line([(px, by - h * 0.20), (px + w * 0.13, by - h * 0.20)], fill=(0, 56, 184), width=2)
    d.line([(px, by - h * 0.10), (px + w * 0.13, by - h * 0.10)], fill=(0, 56, 184), width=2)
    # menorah: stem + three arms a side, gold, with flame dots
    mx, my = x + w * 0.06, gy - h * 0.08
    d.line([(mx, my), (mx, my - 16)], fill=(176, 132, 30), width=2)
    for r in (5, 9, 13):
        d.arc([mx - r, my - 16 - r + 2, mx + r, my - 16 + r - 2], 180, 360,
              fill=(176, 132, 30), width=2)
    for fx in (mx - 13, mx - 9, mx - 5, mx, mx + 5, mx + 9, mx + 13):
        d.ellipse([fx - 1, my - 20, fx + 1, my - 17], fill=(240, 200, 60))
    # 27 / 27 bars, top-right band (kept clear of the scene label bar)
    bx0, bw0 = x + w * 0.52, w * 0.44
    d.rectangle([bx0, y + 6, bx0 + bw0, y + 34], fill=(13, 27, 62))
    d.rectangle([bx0 + 4, y + 10, bx0 + bw0 * 0.50, y + 22], fill=(40, 90, 180))
    d.rectangle([bx0 + bw0 * 0.54, y + 10, bx0 + bw0 - 4, y + 22],
                fill=(120, 150, 210))
    f = SANS_B(10)
    d.text((bx0 + 8, y + 11), "27", font=f, fill=WHITE)
    d.text((bx0 + bw0 * 0.54 + 8, y + 11), "27", font=f, fill=WHITE)
    d.text((bx0 + 4, y + 23), "YASHAR = LIKUD",
           font=SANS_B(8), fill=GOLD_L)


def scene_azores(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (120, 140, 160), (190, 200, 205))
    cloud(d, x + 10, y + 8, 18, (200, 200, 198))
    cloud(d, x + w - 80, y + 16, 14, (200, 200, 198))
    # hillside houses
    d.polygon([(x, y + h * 0.55), (x + w * 0.45, y + h * 0.30),
               (x + w, y + h * 0.52), (x + w, y + h), (x, y + h)],
              fill=(96, 120, 78))
    for hx, hy, s in [(0.10, 0.42, 1.0), (0.42, 0.30, 1.1), (0.68, 0.40, 0.95)]:
        px, py = x + w * hx, y + h * hy
        d.rectangle([px, py, px + 34 * s, py + 22 * s], fill=(245, 240, 225))
        d.polygon([(px - 3, py), (px + 17 * s, py - 13 * s),
                   (px + 37 * s, py)], fill=(178, 52, 38))
        d.rectangle([px + 6 * s, py + 8 * s, px + 12 * s, py + 16 * s],
                    fill=(60, 70, 90))
        d.rectangle([px + 22 * s, py + 8 * s, px + 28 * s, py + 16 * s],
                    fill=(60, 70, 90))
    # flooded street + swept car
    sy = y + h * 0.72
    d.polygon([(x, sy), (x + w, sy + h * 0.06), (x + w, y + h), (x, y + h)],
              fill=(90, 120, 145))
    for i in range(5):
        d.line([(x + 10 + i * 46, sy + 12 + (i % 2) * 8),
                (x + 44 + i * 46, sy + 12 + (i % 2) * 8)],
               fill=(200, 220, 235), width=2)
    cx, cy = x + w * 0.52, y + h * 0.86
    d.rectangle([cx - 26, cy - 12, cx + 26, cy + 2], fill=(178, 32, 32))
    d.polygon([(cx - 16, cy - 12), (cx - 8, cy - 22), (cx + 12, cy - 22),
               (cx + 20, cy - 12)], fill=(200, 60, 50))
    d.rectangle([cx - 12, cy - 19, cx - 2, cy - 13], fill=(180, 220, 240))
    d.rectangle([cx + 2, cy - 19, cx + 10, cy - 13], fill=(180, 220, 240))
    d.ellipse([cx - 18, cy - 2, cx - 6, cy + 8], fill=(20, 20, 20))
    d.ellipse([cx + 8, cy - 2, cx + 20, cy + 8], fill=(20, 20, 20))
    # splash arcs where the wheels meet the flood water
    d.arc([cx - 24, cy + 2, cx - 2, cy + 16], 180, 360, fill=(220, 235, 245), width=2)
    d.arc([cx + 4, cy + 2, cx + 26, cy + 16], 180, 360, fill=(220, 235, 245), width=2)
    # rain streaks
    for rx in range(6, int(w), 26):
        d.line([(x + rx, y + 6), (x + rx - 5, y + 26)], fill=(220, 228, 235), width=1)


def scene_gambia(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (250, 244, 226), (232, 214, 182))
    # table
    ty = y + h * 0.66
    d.rectangle([x, ty, x + w, y + h], fill=(176, 132, 84))
    d.rectangle([x, ty, x + w, ty + 5], fill=(140, 100, 60))
    drums = [(0.10, (232, 180, 30), "Y"), (0.40, (40, 90, 180), "B"),
             (0.70, (178, 40, 40), "R")]
    for fx, col, _ in drums:
        dx, dw = x + w * fx, w * 0.24
        d.rectangle([dx, ty - h * 0.40, dx + dw, ty], fill=col)
        d.ellipse([dx, ty - h * 0.46, dx + dw, ty - h * 0.34], fill=(255, 255, 255))
        d.ellipse([dx + dw * 0.18, ty - h * 0.45, dx + dw * 0.82, ty - h * 0.35],
                  fill=(60, 60, 60))
        d.ellipse([dx + dw * 0.30, ty - h * 0.52, dx + dw * 0.46, ty - h * 0.44],
                  fill=(255, 255, 255), outline=(150, 150, 150))
        d.ellipse([dx + dw * 0.56, ty - h * 0.52, dx + dw * 0.72, ty - h * 0.44],
                  fill=(255, 255, 255), outline=(150, 150, 150))
    # falling marble + motion lines
    mx, my = x + w * 0.52, y + h * 0.16
    d.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=(255, 255, 255),
              outline=(120, 120, 120))
    d.ellipse([mx - 3, my - 3, mx + 1, my + 1], fill=(200, 200, 200))
    for i in range(3):
        d.line([(mx - 2, my + 12 + i * 7), (mx + 2, my + 12 + i * 7)],
               fill=(120, 110, 90), width=2)
    # counting tray with marbles, clear of the scene label bar
    tx, tw2 = x + w * 0.62, w * 0.34
    d.rectangle([tx, y + h - 48, tx + tw2, y + h - 30], fill=(120, 88, 52))
    for i in range(5):
        cx = tx + 8 + i * (tw2 - 16) / 4
        d.ellipse([cx - 4, y + h - 46, cx + 4, y + h - 38],
                  fill=[(232, 180, 30), (40, 90, 180), (178, 40, 40),
                        (232, 180, 30), (40, 90, 180)][i])
    d.text((x + w * 0.60, y + 8), "1 MARBLE = 1 VOTE", font=SANS_B(9),
           fill=NAVY)


# ------------------------------------------------------------ pictured scenes
def scene_gaza(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (232, 150, 90), (200, 170, 150))
    d.ellipse([x + w - 34, y + 6, x + w - 8, y + 32], fill=(245, 200, 120))
    by = y + h * 0.62
    for bx, bw, bh in [(0.04, 0.24, 0.42), (0.32, 0.18, 0.55), (0.54, 0.22, 0.38),
                       (0.80, 0.16, 0.48)]:
        px = x + w * bx
        d.rectangle([px, by - h * bh, px + w * bw, by + h * 0.38],
                    fill=(110, 95, 80))
        for wy in range(2):
            for wx in range(3):
                d.rectangle([px + 4 + wx * 9, by - h * bh + 6 + wy * 10,
                             px + 9 + wx * 9, by - h * bh + 11 + wy * 10],
                            fill=(250, 210, 130))
    d.rectangle([x, by + h * 0.38, x + w, y + h], fill=(90, 78, 66))
    smoke(d, x + w * 0.42, y + h * 0.28, 9, (90, 85, 85))
    flame(d, x + w * 0.62, by - h * 0.30, 9)


def scene_kyiv(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (10, 16, 44), (30, 50, 96))
    for sx, sy in [(10, 8), (50, 16), (120, 6), (170, 20), (90, 26), (150, 34)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    d.ellipse([x + w - 30, y + 6, x + w - 12, y + 24], fill=(230, 228, 200))
    by = y + h * 0.72
    for bx, bw, bh in [(0.02, 0.14, 0.30), (0.20, 0.10, 0.44), (0.34, 0.16, 0.26),
                       (0.54, 0.12, 0.38), (0.70, 0.14, 0.30), (0.88, 0.10, 0.40)]:
        px = x + w * bx
        d.rectangle([px, by - h * bh, px + w * bw, by], fill=(16, 20, 36))
        d.rectangle([px + 3, by - h * bh + 4, px + 7, by - h * bh + 8],
                    fill=(250, 200, 90))
    d.rectangle([x, by, x + w, y + h], fill=(12, 16, 30))
    # drones + trails
    for dx, dy in [(0.25, 0.30), (0.55, 0.22), (0.78, 0.38)]:
        px, py = x + w * dx, y + h * dy
        d.line([(px - 14, py + 10), (px, py)], fill=(240, 120, 60), width=2)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(240, 60, 40))
    d.ellipse([x + w * 0.40, y + h * 0.52, x + w * 0.40 + 14, y + h * 0.52 + 14],
              fill=(255, 220, 80))


def scene_mh370(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (140, 190, 220), (200, 220, 235))
    cloud(d, x + 8, y + 8, 12)
    cloud(d, x + w - 60, y + 14, 10)
    sy = y + h * 0.52
    d.rectangle([x, sy, x + w, y + h], fill=(24, 80, 130))
    for i in range(5):
        d.line([(x + 6 + i * 36, sy + 8 + (i % 3) * 9),
                (x + 30 + i * 36, sy + 8 + (i % 3) * 9)],
               fill=(120, 180, 220), width=2)
    # search vessel
    vx = x + w * 0.12
    d.polygon([(vx, sy + 4), (vx + w * 0.42, sy + 4), (vx + w * 0.38, sy + 18),
               (vx + w * 0.04, sy + 18)], fill=(240, 240, 235))
    d.rectangle([vx + w * 0.26, sy - 14, vx + w * 0.34, sy + 4], fill=(200, 60, 40))
    d.line([(vx + w * 0.30, sy - 14), (vx + w * 0.30, sy - 26)], fill=(60, 60, 60), width=2)
    d.line([(vx + w * 0.30, sy - 26), (vx + w * 0.38, sy - 20)], fill=(60, 60, 60), width=2)
    # sonar cone + dotted search grid
    for i in range(3):
        d.arc([vx + w * 0.30 - 12 - i * 8, sy + 18,
               vx + w * 0.30 + 12 + i * 8, sy + 44 + i * 6],
              0, 180, fill=(160, 210, 240), width=2)
    for gx in range(4):
        for gy in range(2):
            d.ellipse([x + w * (0.62 + gx * 0.09) - 1, y + h - 16 + gy * 9,
                       x + w * (0.62 + gx * 0.09) + 1, y + h - 14 + gy * 9],
                      fill=(200, 230, 245))
    d.rectangle([x + w * 0.60, y + h - 24, x + w * 0.97, y + h - 4],
                outline=(200, 230, 245), width=1)


def scene_wallst(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (16, 40, 34), (30, 70, 60))
    by = y + h * 0.70
    for bx, bw, bh in [(0.02, 0.12, 0.34), (0.16, 0.10, 0.48), (0.80, 0.12, 0.40),
                       (0.92, 0.08, 0.28)]:
        px = x + w * bx
        d.rectangle([px, by - h * bh, px + w * bw, by], fill=(10, 24, 22))
        for wy in range(3):
            d.rectangle([px + 3, by - h * bh + 5 + wy * 8,
                         px + 7, by - h * bh + 9 + wy * 8], fill=(255, 210, 90))
    d.rectangle([x, by, x + w, y + h], fill=(12, 28, 26))
    # big clock
    cx, cy, r = x + w * 0.50, y + h * 0.38, h * 0.34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(210, 255, 220),
              outline=(20, 90, 50), width=3)
    for a in range(12):
        import math
        ang = a * math.pi / 6
        d.line([(cx + (r - 3) * math.sin(ang), cy - (r - 3) * math.cos(ang)),
                (cx + (r - 7) * math.sin(ang), cy - (r - 7) * math.cos(ang))],
               fill=(30, 60, 40), width=2)
    d.line([(cx, cy), (cx, cy - r * 0.62)], fill=(20, 60, 30), width=3)
    d.line([(cx, cy), (cx + r * 0.45, cy - r * 0.30)], fill=(20, 60, 30), width=3)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(20, 60, 30))
    # rising chart
    pts = [(x + w * 0.06, y + h * 0.62), (x + w * 0.22, y + h * 0.56),
           (x + w * 0.34, y + h * 0.60), (x + w * 0.62, y + h * 0.48),
           (x + w * 0.78, y + h * 0.52), (x + w * 0.94, y + h * 0.40)]
    d.line(pts, fill=(90, 230, 130), width=3)
    d.polygon([(x + w * 0.94, y + h * 0.40), (x + w * 0.90, y + h * 0.44),
               (x + w * 0.94, y + h * 0.48)], fill=(90, 230, 130))


def scene_space(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(8, 10, 26))
    for sx, sy in [(8, 6), (40, 18), (90, 8), (140, 22), (170, 10), (60, 30),
                   (120, 34), (20, 38)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    # earth arc bottom
    d.pieslice([x - w * 0.2, y + h * 0.82, x + w * 1.2, y + h * 1.9],
               180, 360, fill=(30, 90, 180))
    d.arc([x - w * 0.2, y + h * 0.82, x + w * 1.2, y + h * 1.9],
          180, 360, fill=(120, 200, 255), width=2)
    # satellite
    sx, sy = x + w * 0.14, y + h * 0.26
    d.rectangle([sx, sy, sx + 26, sy + 12], fill=(180, 180, 190))
    d.rectangle([sx - 16, sy + 2, sx, sy + 10], fill=(40, 90, 180))
    d.rectangle([sx + 26, sy + 2, sx + 42, sy + 10], fill=(40, 90, 180))
    d.line([(sx + 13, sy + 12), (sx + 13, sy + 18)], fill=(150, 150, 150), width=2)
    # beam to missile
    mx, my = x + w * 0.72, y + h * 0.30
    d.line([(sx + 30, sy + 16), (mx - 4, my + 4)], fill=(255, 220, 60), width=3)
    d.polygon([(mx, my), (mx + 18, my + 4), (mx, my + 8)], fill=(220, 220, 225))
    d.rectangle([mx + 18, my + 1, mx + 26, my + 7], fill=(200, 60, 40))
    flame(d, mx + 28, my + 4, 5)


def scene_f1(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (18, 24, 60), (60, 80, 140))
    for fx in (0.12, 0.50, 0.88):
        px = x + w * fx
        d.line([(px, y + 4), (px, y + h * 0.42)], fill=(200, 200, 200), width=2)
        d.ellipse([px - 7, y + 2, px + 7, y + 12], fill=(255, 240, 150))
    ty = y + h * 0.66
    d.rectangle([x, ty, x + w, y + h], fill=(40, 44, 52))
    d.line([(x, ty + 10), (x + w, ty + 10)], fill=(240, 240, 240), width=2)
    for i in range(6):
        d.line([(x + 6 + i * 34, ty + 10), (x + 20 + i * 34, ty + 10)],
               fill=(230, 30, 30), width=2)
    # race car
    cx, cy = x + w * 0.42, ty + 2
    d.polygon([(cx - 52, cy + 8), (cx - 40, cy - 2), (cx - 8, cy - 6),
               (cx + 34, cy - 2), (cx + 52, cy + 4), (cx + 52, cy + 8)],
              fill=(200, 30, 40))
    d.polygon([(cx - 6, cy - 6), (cx + 6, cy - 14), (cx + 22, cy - 14),
               (cx + 28, cy - 4)], fill=(30, 30, 40))
    d.rectangle([cx + 40, cy - 12, cx + 54, cy - 2], fill=(30, 30, 40))
    d.ellipse([cx - 34, cy + 2, cx - 18, cy + 14], fill=(12, 12, 12))
    d.ellipse([cx + 20, cy + 2, cx + 36, cy + 14], fill=(12, 12, 12))
    d.ellipse([cx - 30, cy + 5, cx - 22, cy + 11], fill=(120, 120, 120))
    d.ellipse([cx + 24, cy + 5, cx + 32, cy + 11], fill=(120, 120, 120))
    # checkered flag + P1 board
    d.line([(x + w - 30, y + 8), (x + w - 30, y + h * 0.42)], fill=(220, 220, 220), width=2)
    for r in range(2):
        for c in range(3):
            d.rectangle([x + w - 30 + c * 7, y + 8 + r * 7,
                         x + w - 23 + c * 7, y + 15 + r * 7],
                        fill=(20, 20, 20) if (r + c) % 2 == 0 else WHITE)
    d.rectangle([x + 6, y + 6, x + 34, y + 22], fill=(20, 20, 20))
    d.text((x + 10, y + 8), "P1", font=SANS_B(12), fill=(255, 220, 60))


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 84, 52))
    bs, bx, by = h * 0.62 / 4, x + 6, y + 6
    for r in range(4):
        for c in range(4):
            col = (240, 220, 190) if (r + c) % 2 == 0 else (90, 60, 40)
            d.rectangle([bx + c * bs, by + r * bs, bx + (c + 1) * bs,
                         by + (r + 1) * bs], fill=col)
    # white king + black queen (simple crowns)
    kx, ky = bx + 1.5 * bs, by + 1.5 * bs
    d.ellipse([kx - 7, ky - 2, kx + 7, ky + 8], fill=(250, 250, 245))
    d.rectangle([kx - 6, ky - 10, kx + 6, ky - 2], fill=(250, 250, 245))
    d.polygon([(kx - 6, ky - 10), (kx - 9, ky - 16), (kx - 3, ky - 12),
               (kx, ky - 17), (kx + 3, ky - 12), (kx + 9, ky - 16),
               (kx + 6, ky - 10)], fill=(250, 250, 245))
    qx, qy = bx + 2.5 * bs, by + 2.5 * bs
    d.ellipse([qx - 7, qy - 2, qx + 7, qy + 8], fill=(25, 25, 25))
    d.rectangle([qx - 6, qy - 10, qx + 6, qy - 2], fill=(25, 25, 25))
    d.ellipse([qx - 2, qy - 15, qx + 2, qy - 11], fill=(25, 25, 25))
    # score strip
    d.rectangle([x + w * 0.62, y + 6, x + w - 6, y + h - 6], fill=(20, 20, 26))
    d.text((x + w * 0.62 + 6, y + 10), "5½–3½", font=SANS_B(13), fill=WHITE)
    d.text((x + w * 0.62 + 6, y + 30), "GAME 10", font=SANS_B(9), fill=GOLD_L)
    d.text((x + w * 0.62 + 6, y + 44), "GUKESH", font=SANS_B(9), fill=WHITE)
    d.text((x + w * 0.62 + 6, y + 56), "MUST WIN", font=SANS_B(9), fill=WHITE)


def scene_ai(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
    for i in range(5):
        d.line([(x + 8 + i * 34, y + 8), (x + 8 + i * 34, y + h - 8)],
               fill=(40, 70, 120), width=1)
        d.ellipse([x + 4 + i * 34, y + h - 12, x + 12 + i * 34, y + h - 4],
                  fill=(90, 160, 220))
    # padlock
    cx, cy = x + w * 0.38, y + h * 0.52
    d.arc([cx - 16, cy - 26, cx + 16, cy + 2], 180, 360, fill=(240, 200, 60), width=5)
    d.rounded_rectangle([cx - 22, cy - 6, cx + 22, cy + 22], radius=4,
                        fill=(240, 200, 60))
    d.ellipse([cx - 4, cy + 2, cx + 4, cy + 10], fill=(16, 24, 48))
    d.rectangle([cx - 2, cy + 8, cx + 2, cy + 16], fill=(16, 24, 48))
    # warning triangle
    tx, ty = x + w * 0.76, y + h * 0.30
    d.polygon([(tx, ty - 14), (tx + 14, ty + 10), (tx - 14, ty + 10)],
              fill=(230, 40, 40))
    d.text((tx - 2, ty - 8), "!", font=SANS_B(14), fill=WHITE)


def scene_scs(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (150, 195, 225), (200, 225, 240))
    cloud(d, x + 10, y + 6, 12)
    sy = y + h * 0.58
    d.rectangle([x, sy, x + w, y + h], fill=(30, 100, 150))
    for i in range(5):
        d.line([(x + 6 + i * 36, sy + 8 + (i % 3) * 8),
                (x + 30 + i * 36, sy + 8 + (i % 3) * 8)],
               fill=(140, 200, 235), width=2)
    # grey coast-guard ship (left) firing water cannon
    sx = x + w * 0.06
    d.polygon([(sx, sy + 2), (sx + w * 0.34, sy + 2), (sx + w * 0.30, sy + 14),
               (sx + w * 0.04, sy + 14)], fill=(120, 125, 130))
    d.rectangle([sx + w * 0.20, sy - 12, sx + w * 0.28, sy + 2], fill=(200, 200, 200))
    # white ship (right)
    ex = x + w * 0.62
    d.polygon([(ex, sy + 2), (ex + w * 0.32, sy + 2), (ex + w * 0.28, sy + 14),
               (ex + w * 0.04, sy + 14)], fill=(245, 245, 240))
    d.rectangle([ex + w * 0.10, sy - 10, ex + w * 0.20, sy + 2], fill=(220, 220, 215))
    # water-cannon arc
    for t in range(9):
        px = sx + w * 0.30 + t * (w * 0.34) / 8
        py = sy - 12 - 14 * (1 - ((t - 4) / 4.0) ** 2)
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(220, 240, 250))


def scene_georgia(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (30, 60, 110), (70, 110, 170))
    # crowd dots
    for i in range(24):
        cx = x + 8 + (i % 12) * 15
        cy = y + 8 + (i // 12) * 9
        d.ellipse([cx, cy, cx + 5, cy + 5],
                  fill=[(200, 40, 40), (240, 240, 240), (30, 30, 30)][i % 3])
    # field
    fy = y + h * 0.42
    d.rectangle([x, fy, x + w, y + h], fill=(30, 130, 60))
    for i in range(5):
        d.line([(x + 10 + i * 42, fy + 4), (x + 10 + i * 42, y + h - 4)],
               fill=(220, 240, 220), width=1)
    d.rectangle([x, fy, x + 14, y + h], fill=(178, 30, 30))
    # scoreboard
    d.rectangle([x + w * 0.30, y + 6, x + w * 0.72, y + 30], fill=(15, 15, 20))
    d.text((x + w * 0.30 + 6, y + 9), "34–17", font=SANS_B(15), fill=(255, 220, 60))
    # trophy
    tx, ty = x + w * 0.82, y + h * 0.62
    d.polygon([(tx - 8, ty - 10), (tx + 8, ty - 10), (tx + 5, ty + 2),
               (tx - 5, ty + 2)], fill=(240, 200, 60))
    d.arc([tx - 14, ty - 12, tx - 4, ty - 2], 90, 270, fill=(240, 200, 60), width=2)
    d.arc([tx + 4, ty - 12, tx + 14, ty - 2], 270, 90, fill=(240, 200, 60), width=2)
    d.rectangle([tx - 2, ty + 2, tx + 2, ty + 10], fill=(240, 200, 60))
    d.rectangle([tx - 7, ty + 10, tx + 7, ty + 13], fill=(240, 200, 60))


# ------------------------------------------------------------------- map
LAND = (222, 208, 170)
SEA = (178, 205, 225)

CONTINENTS = {
    "N America": [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 72),
                  (-80, 73), (-65, 60), (-55, 52), (-60, 45), (-75, 38),
                  (-80, 32), (-85, 29), (-90, 21), (-97, 26), (-105, 20),
                  (-110, 24), (-120, 34), (-125, 42), (-130, 55), (-150, 60),
                  (-165, 60)],
    "Greenland": [(-55, 60), (-45, 60), (-40, 70), (-55, 75), (-65, 72)],
    "S America": [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-50, -2),
                  (-40, -8), (-35, -12), (-40, -22), (-50, -30), (-58, -38),
                  (-65, -45), (-70, -52), (-73, -40), (-75, -25), (-80, -15),
                  (-82, -5)],
    "Africa": [(-17, 15), (-10, 5), (-5, 0), (0, -5), (10, -8), (12, -17),
               (18, -25), (25, -32), (32, -28), (35, -20), (40, -12),
               (42, -2), (48, 5), (51, 11), (45, 12), (40, 15), (38, 20),
               (35, 28), (30, 32), (20, 35), (10, 37), (0, 35), (-8, 32),
               (-15, 25), (-17, 18)],
    "Europe": [(-10, 36), (-5, 40), (-2, 44), (0, 46), (5, 50), (8, 55),
               (10, 58), (15, 58), (20, 60), (25, 62), (30, 65), (35, 66),
               (40, 68), (35, 60), (30, 55), (28, 50), (25, 45), (22, 40),
               (18, 38), (15, 38), (10, 38), (5, 38), (0, 38), (-5, 36)],
    "Asia": [(35, 68), (45, 68), (55, 70), (65, 72), (75, 73), (90, 75),
             (110, 76), (130, 72), (150, 70), (170, 66), (178, 65),
             (170, 60), (160, 58), (155, 52), (145, 45), (140, 40),
             (135, 35), (130, 32), (125, 30), (120, 25), (115, 20),
             (110, 15), (105, 10), (100, 8), (95, 12), (90, 18), (85, 22),
             (80, 15), (75, 10), (72, 20), (68, 24), (62, 26), (57, 28),
             (52, 28), (48, 30), (44, 32), (40, 36), (38, 36), (36, 36),
             (35, 40), (38, 45), (40, 50), (38, 55), (35, 60)],
    "Australia": [(113, -22), (115, -32), (120, -34), (130, -32), (140, -38),
                  (150, -37), (153, -28), (150, -22), (145, -15), (140, -12),
                  (135, -12), (130, -13), (125, -15), (120, -18), (114, -20)],
}

PINS = {  # story no -> (lon, lat)
    1: (57, 26), 2: (35, 31), 3: (-28, 38), 4: (-16, 13), 5: (34, 31),
    6: (30, 50), 7: (95, -35), 8: (-74, 40), 9: (116, 40), 10: (54, 24),
    11: (6, 46), 12: (-122, 37), 13: (115, 12), 14: (-84, 33),
}


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA, outline=LINE)
    def proj(lon, lat, bx, by, bw, bh, lon0, lon1, lat0, lat1):
        return (bx + (lon - lon0) / (lon1 - lon0) * bw,
                by + (lat1 - lat) / (lat1 - lat0) * bh)
    for poly in CONTINENTS.values():
        pts = [proj(lon, lat, x, y, w, h, -170, 190, -58, 78) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=(150, 140, 110))
    for num, (lon, lat) in PINS.items():
        px, py = proj(lon, lat, x, y, w, h, -170, 190, -58, 78)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=WHITE, width=1)
        t = str(num)
        f = SANS_B(8 if len(t) < 2 else 7)
        d.text((px - f.getlength(t) / 2, py - 5), t, font=f, fill=WHITE)
    nx, ny = proj(-74, 40, x, y, w, h, -170, 190, -58, 78)
    d.text((nx + 10, ny - 5), "NEW YORK", font=SANS_B(8), fill=INK)
    hx2, hy2 = proj(57, 26, x, y, w, h, -170, 190, -58, 78)
    d.text((hx2 + 10, hy2 - 5), "HORMUZ", font=SANS_B(8), fill=INK)
    # Middle East inset
    ix, iy, iw, ih = x + w - 118, y + h - 52, 112, 46
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(225, 232, 238),
                outline=NAVY, width=1)
    d.text((ix + 4, iy + 2), "MIDDLE EAST", font=SANS_B(7), fill=NAVY)
    for num, (lon, lat) in PINS.items():
        if num in (1, 2, 5, 10):
            px, py = proj(lon, lat, ix + 4, iy + 12, iw - 8, ih - 16,
                          30, 62, 10, 42)
            d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED,
                      outline=WHITE, width=1)
            t = str(num)
            f = SANS_B(7)
            d.text((px - f.getlength(t) / 2, py - 4), t, font=f, fill=WHITE)


# ------------------------------------------------------------------- data
F1_HEADLINE = "F1 finale in Abu Dhabi today"
F1_BODY = ("Hadjar starts from his first pole; Antonelli already "
           "champion.")
F1_BADGE = "TODAY"

HEROES = [
    dict(num=1, scene=scene_hormuz, label="5 SHIPS · IRGC CLAIM",
         kicker="MIDDLE EAST · STRAIT OF HORMUZ",
         headline="Iran says five tankers are on fire in Hormuz",
         body=("IRGC navy says the ships ran crude on 'unauthorised "
               "routes'. MT Desh Viraat hit off Fujairah; 33 crew safe."),
         why="A fifth of the world's oil sails through the strait.",
         badge="CLAIM", source="IRGC via Al Jazeera · Times of India"),
    dict(num=2, scene=scene_knesset, label="KNESSET · 61 OF 120 NEEDED",
         kicker="MIDDLE EAST · ISRAEL",
         headline="Eisenkot's deadline to oust Netanyahu",
         body=("Six of Bennett's MKs join his Yashar: 27 seats, level "
               "with Likud. He must show the president a coalition."),
         why="Netanyahu's long rule is on the line.",
         badge="TODAY", source="Reuters · AP · ToI"),
    dict(num=3, scene=scene_azores, label="SÃO MIGUEL, AZORES",
         kicker="EUROPE · PORTUGAL",
         headline="Floods sweep cars through Azores streets",
         body=("Torrential rain swamps São Miguel: five hurt, cars "
               "carried down streets in videos shared overnight."),
         why="Cars and streets swamped on the Azores' main island.",
         badge="CONFIRMED", source="Al Jazeera 00:21 UTC · ST"),
    dict(num=4, scene=scene_gambia, label="POLLING STATION · COUNT UNDER WAY",
         kicker="AFRICA · THE GAMBIA",
         headline="Gambia counts its marbles: result due",
         body=("64% counted at 10:00 GMT: Barrow 164,694 votes (49.90%), "
               "Darboe 92,204 (27.94%). Result due tonight."),
         why="A Barrow win means 15 years in power.",
         badge="COUNTING", source="IEC via Alkamba Times"),
]

PICTURED = [
    dict(num=5, scene=scene_gaza,
         headline="Israel says Hamas military chief killed",
         body=("Fifth wing chief since Oct 2023, killed in an overnight "
               "Gaza City strike."),
         badge="CONFIRMED", source="Reuters · IDF"),
    dict(num=6, scene=scene_kyiv,
         headline="Kyiv hit by 123 drones and 25 missiles",
         body=("Overnight barrage kills 12+ across Ukraine; all 25 cruise "
               "missiles downed."),
         badge="REPORTED", source="Zelenskyy · Euronews"),
    dict(num=7, scene=scene_mh370,
         headline="MH370 search resumes after 12 years",
         body=("Ocean Infinity restarts the seabed hunt today; 239 aboard; "
               "$70m fee."),
         badge="CONFIRMED", source="Reuters"),
    dict(num=8, scene=scene_wallst,
         headline="Wall Street goes 23 hours tonight",
         body=("Nasdaq and NYSE Arca start 23-hours-a-day trading tonight."),
         badge="OFFICIAL", source="Nasdaq · NYSE"),
    dict(num=9, scene=scene_space,
         headline="US: China space-weapon test 'brazen'",
         body=("A satellite shot at a missile in an October test, Adm. "
               "Paparo says."),
         badge="OFFICIAL", source="Reuters"),
    dict(num=10, scene=scene_f1,
         headline=F1_HEADLINE, body=F1_BODY, badge=F1_BADGE, source="F1"),
    dict(num=11, scene=scene_chess,
         headline="Gukesh must win Game 10 today",
         body=("Sindarov leads 5½–3½; Game 10 at 14:00 UTC, Gukesh has "
               "White."),
         badge="TODAY", source="FIDE · Chess.com"),
    dict(num=12, scene=scene_ai,
         headline="AI models found flaws in internet crypto",
         body=("Unreleased models found flaws in internet crypto maths; "
               "NSA told."),
         badge="CONFIRMED", source="Anthropic · OpenAI"),
    dict(num=13, scene=scene_scs,
         headline="Water-cannon clash: US rebukes China",
         body=("CCG-4304 fired twice at BRP Teresa Magbanua; the US "
               "condemns it."),
         badge="CONFIRMED", source="Reuters · PCG"),
    dict(num=14, scene=scene_georgia,
         headline="Georgia take 3rd straight SEC title",
         body=("No. 1 Georgia beats No. 3 Texas 34–17 in the final SEC "
               "title game."),
         badge="CONFIRMED", source="AP · NBC"),
]

ALSO = [
    (15, "Fort Hood gunman executed by firing squad (Sat)", "AP"),
    (16, "Fujian tunnel fire kills 26 (Fri)", "CCTV"),
    (17, "Reko Diq siege ends; 8 hostages dead, mine shut (Fri–Sat)", "AP"),
    (18, "Two Ebola drivers killed in Congo attack", "WHO"),
    (19, "Odisha hooch tragedy toll rises to 37", "ToI"),
    (20, "India: Lok Sabha set to grow to 850 seats", "AP"),
    (21, "China drives off Japanese boat at Senkaku, second day", "Reuters"),
    (22, "Houthis fire missile at Saudi port; Riyadh drones downed", "Arab News"),
    (23, "Trump renews 300% tariff threat", "Reagan Forum"),
    (24, "RBI: Sensex +430 to 83,797 after 50bp hike to 6.00%", "ToI"),
    (25, "Ladakh polls: Congress 33 hill-council seats, BJP 10", "ToI"),
    (26, "Doha Forum closes Sunday; 6,750 participants", "Doha Forum"),
    (27, "Sixers win WBBL by one wicket, one ball", "Cricinfo"),
    (28, "F2: Dunne champion as title rival Tsolov crashes", "F1"),
    (29, "F1 extends Abu Dhabi finale deal until 2040", "F1"),
    (30, "Fed decision due Wednesday 9 Dec", "Reuters"),
    (31, "Ukraine gets first Gripen jets at start of 2027", "Euronews"),
    (32, "Finland marks 109 years of independence today", "Yle"),
    (33, "Vande Bharat sleeper trains run at 112% occupancy", "ToI"),
    (34, "Australia bakes above 40°C; Tasmania back-burns", "ABC AU"),
]

NUMBERS = [
    ("5", "TANKERS ABLAZE", "IRGC CLAIM"),
    ("164,694", "BARROW VOTES", "64% OF GAMBIA IN"),
    ("123", "DRONES AT KYIV", "OVERNIGHT BARRAGE"),
    ("26", "KILLED IN FUJIAN", "TUNNEL FIRE"),
    ("103,630", "TENTS FLOODED", "IN GAZA STORMS"),
    ("239", "SOULS ABOARD MH370", "SEARCH RESUMES"),
]

REGIONS = ("Middle East 4 · S. Asia 6 · Europe 5 · N. America 5 · "
           "E. Asia 3 · Gulf 3 · Global 2 · Oceania 2 · W. Africa 1 · "
           "C. Africa 1 · Israel 1 · Space 1")


# ------------------------------------------------------------------- build
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.text((14, 8), "THE WORLD ON ONE PAGE · EVERY ITEM DATED · NEWS OF "
           "SUNDAY, IN ANY TIME ZONE", font=SANS_B(11), fill=GOLD_L)
    d.text((14, 28), "Sunday 6 December 2026", font=SERIF_B(46), fill=WHITE)
    bx, by, bw, bh = 806, 12, 198, 72
    d.rectangle([bx, by, bx + bw, by + bh], outline=GOLD, width=2)
    d.text((bx + 12, by + 8), "34", font=SERIF_B(40), fill=GOLD)
    d.text((bx + 78, by + 12), "DATED STORIES", font=SANS_B(12), fill=WHITE)
    d.text((bx + 78, by + 30), "12 REGIONS · 14 SCENES", font=SANS_B(10),
           fill=GOLD_L)
    d.text((bx + 78, by + 50), EDITION, font=SANS(9), fill=(200, 200, 200))

    # red subhead
    d.rectangle([0, 96, W, 118], fill=RED)
    d.text((14, 101), "HORMUZ TANKERS ABLAZE · EISENKOT'S MIDNIGHT DEADLINE · "
           "AZORES FLOODS SWEEP CARS · GAMBIA 64% IN · GEORGIA WINS SEC",
           font=SANS_B(13), fill=WHITE)

    # UTC timeline strip
    d.rectangle([0, 118, W, 136], fill=NAVY2)
    d.text((14, 122), "SUNDAY IN UTC", font=SANS_B(10), fill=WHITE)
    d.text((128, 122), "00:01 IRGC claim · 04:56 Desh Viraat hit · 08:04 "
           "Hamas chief killed · 10:00 Gambia 64% in · 13:00 F1 lights out · "
           "14:00 Chess G10 · 21:59 Eisenkot due",
           font=SANS(10), fill=GOLD_L)

    # numbers strip
    cw = (W - 20) / 6
    for i, (num, cap1, cap2) in enumerate(NUMBERS):
        cx = 10 + i * cw
        if i:
            d.line([(cx, 142), (cx, 188)], fill=LINE, width=1)
        f = SERIF_B(30)
        d.text((cx + (cw - f.getlength(num)) / 2, 140), num, font=f, fill=RED_D)
        f2 = SANS_B(9)
        d.text((cx + (cw - f2.getlength(cap1)) / 2, 172), cap1, font=f2, fill=INK)
        d.text((cx + (cw - f2.getlength(cap2)) / 2, 183), cap2, font=f2, fill=GREY)
    d.line([(10, 194), (W - 10, 194)], fill=LINE, width=1)

    # heroes
    hw = (W - 20 - 3 * 8) / 4
    hy, hh = 200, 300
    for i, s in enumerate(HEROES):
        hx = 10 + i * (hw + 8)
        d.rectangle([hx, hy, hx + hw, hy + hh], outline=LINE, width=1,
                    fill=CREAM)
        s["scene"](d, hx + 1, hy + 1, hw - 2, 140)
        chip(d, hx + 6, hy + 6, s["num"])
        lf = SANS_B(9)
        lab = s["label"]
        lw = lf.getlength(lab) + 10
        d.rectangle([hx + 1, hy + 141 - 16, hx + 1 + lw, hy + 141],
                    fill=NAVY)
        d.text((hx + 6, hy + 141 - 14), lab, font=lf, fill=WHITE)
        ty = hy + 148
        d.text((hx + 8, ty), s["kicker"], font=SANS_B(9), fill=RED_D)
        ty += 14
        ty = text_lines(d, hx + 8, ty,
                        wrap(s["headline"], SERIF_B(15), hw - 16),
                        SERIF_B(15), INK, leading=18)
        ty += 3
        ty = text_lines(d, hx + 8, ty,
                        wrap(s["body"], SANS(11), hw - 16),
                        SANS(11), INK, leading=14)
        ty += 4
        ty = text_lines(d, hx + 8, ty,
                        wrap("WHY IT MATTERS: " + s["why"], SERIF_I(10),
                             hw - 16),
                        SERIF_I(10), (60, 60, 60), leading=13)
        bw2 = badge(d, hx + 8, hy + hh - 18, s["badge"])
        d.text((hx + 8 + bw2 + 6, hy + hh - 16), s["source"],
               font=SANS(8), fill=GREY)

    # pictured label
    d.line([(10, 512), (W - 10, 512)], fill=NAVY, width=1)
    d.text((10, 516), "PICTURED — 10 MORE STORIES FROM SUNDAY",
           font=SANS_B(10), fill=NAVY)
    d.text((W - 10 - SANS(9).getlength("ALL DRAWN IN CODE · NO PHOTOS"), 517),
           "ALL DRAWN IN CODE · NO PHOTOS", font=SANS(9), fill=GREY)

    # pictured panels, 2 rows of 5
    pw = (W - 20 - 4 * 8) / 5
    for r in range(2):
        for c in range(5):
            s = PICTURED[r * 5 + c]
            px = 10 + c * (pw + 8)
            py = 534 + r * 126
            d.rectangle([px, py, px + pw, py + 122], outline=LINE, width=1,
                        fill=CREAM)
            s["scene"](d, px + 1, py + 1, pw - 2, 46)
            chip(d, px + 5, py + 5, s["num"], s=12)
            ty = py + 51
            ty = text_lines(d, px + 7, ty,
                            wrap(s["headline"], SERIF_B(12), pw - 14),
                            SERIF_B(12), INK, leading=14)
            ty += 2
            ty = text_lines(d, px + 7, ty,
                            wrap(s["body"], SANS(9), pw - 14),
                            SANS(9), INK, leading=12)
            bw2 = badge(d, px + 7, py + 122 - 16, s["badge"])
            d.text((px + 7 + bw2 + 5, py + 122 - 14), s["source"],
                   font=SANS(8), fill=GREY)

    # map + ALSO
    my = 792
    d.text((10, my), "WHERE SUNDAY HAPPENED — PINS = STORY NOS.",
           font=SANS_B(10), fill=NAVY)
    d.text((344, my), "ALSO ON SUNDAY 6 DECEMBER — 20 MORE",
           font=SANS_B(10), fill=NAVY)
    draw_map(d, 10, my + 16, 326, 112)
    f_also = SANS(10)
    for col in range(2):
        ax = 344 + col * 338
        for j in range(10):
            num, txt, src = ALSO[col * 10 + j]
            ay = my + 16 + j * 11
            item = f"{num} {txt} — {src}"
            while f_also.getlength(item) > 332 and len(txt) > 10:
                txt = txt[:-1]
                item = f"{num} {txt}… — {src}"
            d.text((ax, ay), item, font=f_also, fill=INK)

    # region bar
    d.line([(10, 934), (W - 10, 934)], fill=LINE, width=1)
    d.text((10, 938), "REGIONS:", font=SANS_B(10), fill=NAVY)
    d.text((72, 938), REGIONS, font=SANS(10), fill=INK)

    # date check
    d.rectangle([10, 954, W - 10, 992], outline=RED, width=2)
    d.text((16, 958), "DATE CHECK —", font=SANS_B(10), fill=RED_D)
    d.text((108, 958), "Built 13:30 UTC from reporting published on 6 Dec. "
           "Outcomes pending: Gambia declaration, Eisenkot deadline, "
           "F1 result, Chess Game 10.", font=SANS(10), fill=INK)
    d.text((16, 970), "REPORTED ON 6 DEC, HAPPENED EARLIER: Fort Hood "
           "execution (Sat) · Reko Diq siege (Fri–Sat) · Fujian tunnel fire "
           "(Fri) · WBBL final (Sat) · RBI hike (Fri) · Georgia SEC (Sat).",
           font=SANS(10), fill=INK)
    d.text((16, 981), "LEFT OUT, NOT 6 DEC: Kyiv embassy damage (3 Dec) · "
           "Türkiye quake M5.5 (3 Dec) · UAE quits Sudan Quad (2 Dec) · "
           "Epstein vote (2 Dec) · Cyprus vote 24 May · Sri Lanka 355 NOT "
           "used (DMC 1 Dec 2025).", font=SANS(9), fill=INK)

    # footer
    d.text((10, 996), "HOW SURE:  OFFICIAL = government / institution "
           "statement · CONFIRMED = two independent reports · REPORTED = "
           "one trusted report · CLAIM = one side alleges, not verified · "
           "TODAY = scheduled, outcome pending", font=SANS(9), fill=GREY)
    d.text((10, 1008), "Sources: Al Jazeera · Reuters · AP · BBC · Times of "
           "India · NWS · SFC · FIDE · F1 · WHO · Nasdaq · IEC · UKMTO · "
           "Doha Forum. All drawings original, made in code — no photos.",
           font=SANS(9), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
