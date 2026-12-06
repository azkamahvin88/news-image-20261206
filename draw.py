# Sunday 6 December 2026 — The World in One Day (news-image-20261206 v2)
# Reworked by hand in this session: new layout, new scenes, new story
# selection. PIL + DejaVu only; no photos, no network, no clock, no
# randomness. Renders entry.png 1024x1024, deterministic.
#
# What changed vs v1: heroes are now the stories that actually happened
# ON 6 Dec (Hormuz claim, Eisenkot deadline, Azores floods) instead of
# 4-5 Dec stories reported on the 6th; the UTC timeline moves to the top
# under the masthead; the map is light with a Middle East zoom inset;
# 15 pictured panels now include the verified 6 Dec stories v1 missed
# (Wall Street 23h, Tver, South China Sea, Gaza tents, tornado risk,
# Machado, AI crypto flaws, space weapon, chess Game 10) while keeping
# v1's exclusives (MH370, Reko Diq, WBBL, Ebola, Odisha, Senkaku).
# v2.1 rework: pictured cut 15 -> 12 (2 rows of 6, bigger panels) for
# legibility; Machado / tornado / Reko Diq move to ALSO (19 items).

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
FONTS = "/usr/share/fonts/truetype/dejavu/"

def load(name, size):
    return ImageFont.truetype(FONTS + name, size)

SERIF_B = lambda s: load("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: load("DejaVuSerif.ttf", s)
SANS_B = lambda s: load("DejaVuSans-Bold.ttf", s)
SANS = lambda s: load("DejaVuSans.ttf", s)

# palette
NAVY = (13, 32, 58)
NAVY2 = (24, 54, 94)
GOLD = (198, 158, 38)
GOLD_L = (233, 198, 92)
PAPER = (248, 244, 235)
INK = (18, 18, 18)
MUTE = (96, 93, 84)
RED = (172, 28, 34)
TEAL = (13, 104, 104)
GREEN = (18, 90, 40)
AMBER = (122, 76, 0)
LINEC = (203, 195, 176)
SKY = (133, 176, 212)
SEA = (198, 219, 233)
LAND = (208, 192, 156)

canvas = Image.new("RGB", (PAGE, PAGE), PAPER)
cv = ImageDraw.Draw(canvas, "RGBA")


def wrap_words(text, font, maxw):
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if cv.textlength(trial, font=font) <= maxw:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para(x, y, text, font, maxw, fill, leading=None, limit=None):
    lines = wrap_words(text, font, maxw)
    if limit:
        lines = lines[:limit]
    step = leading or int(font.size * 1.2)
    for line in lines:
        cv.text((x, y), line, font=font, fill=fill)
        y += step
    return y


def pill(x, y, label, fill, fg=(255, 255, 255), size=11, pad=5, h=17):
    font = SANS_B(size)
    w = cv.textlength(label, font=font) + pad * 2
    cv.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=fill)
    cv.text((x + pad, y + (h - size) // 2 - 1), label, font=font, fill=fg)
    return w


BADGE_FILL = {"OFFICIAL": GREEN, "CONFIRMED": GREEN, "REPORTED": AMBER,
              "CLAIM": RED, "TODAY": TEAL}


def how_sure(x, y, label, h=15):
    return pill(x, y, label, BADGE_FILL.get(label, (90, 90, 90)), size=9, h=h)


# ------------------------------------------------------------------ scenes
# Each painter receives the box (x0, y0, x1, y1) and draws a flat scene.

def _box(x0, y0, x1, y1):
    return x1 - x0, y1 - y0, (x0 + x1) // 2, (y0 + y1) // 2


def paint_hormuz(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(18, 26, 48))
    for sx, sy in [(0.1, 0.15), (0.3, 0.08), (0.55, 0.18), (0.8, 0.1), (0.92, 0.22)]:
        cv.ellipse([x0 + w * sx, y0 + h * sy, x0 + w * sx + 3, y0 + h * sy + 3], fill=(255, 255, 255))
    cv.rectangle([x0, y0 + h * .58, x1, y1], fill=(16, 52, 76))
    # tanker 1 (left, burning)
    cv.rectangle([x0 + w * .06, y0 + h * .46, x0 + w * .48, y0 + h * .60], fill=(120, 32, 32))
    cv.rectangle([x0 + w * .30, y0 + h * .34, x0 + w * .42, y0 + h * .46], fill=(235, 235, 235))
    cv.ellipse([x0 + w * .12, y0 + h * .22, x0 + w * .26, y0 + h * .40], fill=(255, 150, 40))
    cv.ellipse([x0 + w * .16, y0 + h * .28, x0 + w * .22, y0 + h * .38], fill=(255, 220, 90))
    # tanker 2 (right, burning)
    cv.rectangle([x0 + w * .56, y0 + h * .50, x0 + w * .94, y0 + h * .62], fill=(90, 90, 100))
    cv.rectangle([x0 + w * .76, y0 + h * .38, x0 + w * .86, y0 + h * .50], fill=(210, 210, 210))
    cv.ellipse([x0 + w * .62, y0 + h * .26, x0 + w * .74, y0 + h * .42], fill=(255, 150, 40))
    cv.ellipse([x0 + w * .65, y0 + h * .31, x0 + w * .71, y0 + h * .39], fill=(255, 220, 90))
    # fire glow on water
    cv.ellipse([x0 + w * .10, y0 + h * .62, x0 + w * .30, y0 + h * .78], fill=(255, 140, 40))
    cv.ellipse([x0 + w * .60, y0 + h * .64, x0 + w * .78, y0 + h * .80], fill=(255, 140, 40))


def paint_knesset(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(SKY))
    cv.ellipse([x0 + w * .74, y0 + h * .08, x0 + w * .92, y0 + h * .30], fill=(245, 222, 160))
    cv.rectangle([x0, y0 + h * .72, x1, y1], fill=(120, 140, 90))
    # Knesset block with columns
    cv.rectangle([x0 + w * .14, y0 + h * .34, x0 + w * .86, y0 + h * .72], fill=(232, 222, 200))
    cv.polygon([(x0 + w * .14, y0 + h * .34), (cx, y0 + h * .16), (x0 + w * .86, y0 + h * .34)], fill=(210, 196, 168))
    for i in range(6):
        px = x0 + w * (.20 + i * .115)
        cv.rectangle([px, y0 + h * .40, px + w * .045, y0 + h * .72], fill=(180, 166, 138))
    # big clock
    cv.ellipse([x0 + w * .40, y0 + h * .42, x0 + w * .60, y0 + h * .66], fill=(255, 255, 255), outline=NAVY, width=2)
    cv.line([cx, y0 + h * .54, cx, y0 + h * .46], fill=NAVY, width=2)
    cv.line([cx, y0 + h * .54, cx + w * .05, y0 + h * .54], fill=NAVY, width=2)
    cv.rectangle([x0 + w * .06, y0 + h * .78, x0 + w * .94, y0 + h * .86], fill=(90, 110, 70))


def paint_flood(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(110, 130, 145))
    cv.rectangle([x0, y0 + h * .52, x1, y1], fill=(96, 74, 52))
    cv.polygon([(x0, y0 + h * .52), (x1, y0 + h * .60), (x1, y1), (x0, y1)], fill=(84, 66, 104))
    # house roofs poking out
    cv.polygon([(x0 + w * .05, y0 + h * .42), (x0 + w * .20, y0 + h * .28), (x0 + w * .35, y0 + h * .42)], fill=(150, 60, 50))
    cv.polygon([(x0 + w * .62, y0 + h * .46), (x0 + w * .76, y0 + h * .32), (x0 + w * .90, y0 + h * .46)], fill=(150, 60, 50))
    # piled cars
    cv.rectangle([x0 + w * .06, y0 + h * .58, x0 + w * .32, y0 + h * .74], fill=(172, 28, 34))
    cv.rectangle([x0 + w * .10, y0 + h * .61, x0 + w * .28, y0 + h * .67], fill=(178, 208, 228))
    cv.rectangle([x0 + w * .38, y0 + h * .52, x0 + w * .64, y0 + h * .68], fill=(38, 88, 158))
    cv.rectangle([x0 + w * .42, y0 + h * .55, x0 + w * .60, y0 + h * .61], fill=(178, 208, 228))
    cv.rectangle([x0 + w * .66, y0 + h * .66, x0 + w * .90, y0 + h * .82], fill=(218, 218, 218))
    cv.rectangle([x0 + w * .70, y0 + h * .69, x0 + w * .86, y0 + h * .75], fill=(178, 208, 228))
    cv.ellipse([x0 + w * .30, y0 + h * .06, x0 + w * .46, y0 + h * .20], fill=(205, 205, 205))
    cv.ellipse([x0 + w * .56, y0 + h * .12, x0 + w * .72, y0 + h * .26], fill=(175, 175, 175))


def paint_gaza_tower(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(216, 180, 142))
    cv.polygon([(x0 + w * .06, y1), (x0 + w * .06, y0 + h * .48), (x0 + w * .22, y0 + h * .48), (x0 + w * .22, y1)], fill=(152, 132, 112))
    cv.polygon([(x0 + w * .28, y1), (x0 + w * .28, y0 + h * .26), (x0 + w * .52, y0 + h * .26), (x0 + w * .52, y1)], fill=(122, 106, 90))
    cv.polygon([(x0 + w * .58, y1), (x0 + w * .58, y0 + h * .56), (x0 + w * .76, y0 + h * .56), (x0 + w * .76, y1)], fill=(152, 132, 112))
    cv.polygon([(x0 + w * .82, y1), (x0 + w * .82, y0 + h * .42), (x0 + w * .96, y0 + h * .42), (x0 + w * .96, y1)], fill=(122, 106, 90))
    for fy in range(3):
        for fx in range(2):
            cv.rectangle([x0 + w * (.32 + fx * .08), y0 + h * (.34 + fy * .18),
                          x0 + w * (.36 + fx * .08), y0 + h * (.40 + fy * .18)], fill=(233, 197, 92))
    cv.ellipse([x0 + w * .31, y0 + h * .04, x0 + w * .55, y0 + h * .30], fill=(255, 200, 60))
    cv.ellipse([x0 + w * .37, y0 + h * .10, x0 + w * .49, y0 + h * .24], fill=(255, 240, 160))
    cv.ellipse([x0 + w * .60, y0 + h * .30, x0 + w * .74, y0 + h * .46], fill=(180, 180, 180))


def paint_marbles(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(46, 120, 90))
    cv.rectangle([x0, y0 + h * .55, x1, y1], fill=(30, 84, 62))
    # three drums
    for i, col in enumerate([(201, 162, 39), (40, 90, 160), (172, 28, 34)]):
        dx = x0 + w * (.10 + i * .30)
        cv.ellipse([dx, y0 + h * .30, dx + w * .22, y0 + h * .46], fill=col)
        cv.rectangle([dx, y0 + h * .38, dx + w * .22, y0 + h * .72], fill=col)
        cv.ellipse([dx, y0 + h * .64, dx + w * .22, y0 + h * .80], fill=(col[0] // 2 + 20, col[1] // 2 + 20, col[2] // 2 + 20))
    # marbles dropping
    for mx, my, mc in [(0.20, 0.12, (255, 255, 255)), (0.50, 0.08, (255, 255, 255)), (0.78, 0.14, (255, 255, 255))]:
        cv.ellipse([x0 + w * mx, y0 + h * my, x0 + w * mx + w * .07, y0 + h * my + w * .07], fill=mc)


def paint_kyiv(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(16, 24, 48))
    for sx, sy in [(0.12, 0.18), (0.3, 0.1), (0.5, 0.22), (0.7, 0.12), (0.88, 0.2)]:
        cv.ellipse([x0 + w * sx, y0 + h * sy, x0 + w * sx + 3, y0 + h * sy + 3], fill=(255, 255, 255))
    cv.polygon([(x0 + w * .05, y1), (x0 + w * .05, y0 + h * .55), (x0 + w * .18, y0 + h * .55), (x0 + w * .18, y1)], fill=(30, 42, 70))
    cv.polygon([(x0 + w * .22, y1), (x0 + w * .22, y0 + h * .40), (x0 + w * .30, y0 + h * .28), (x0 + w * .38, y0 + h * .40), (x0 + w * .38, y1)], fill=(38, 54, 88))
    cv.polygon([(x0 + w * .45, y1), (x0 + w * .45, y0 + h * .62), (x0 + w * .60, y0 + h * .62), (x0 + w * .60, y1)], fill=(30, 42, 70))
    cv.polygon([(x0 + w * .66, y1), (x0 + w * .66, y0 + h * .48), (x0 + w * .80, y0 + h * .48), (x0 + w * .80, y1)], fill=(38, 54, 88))
    cv.polygon([(x0 + w * .84, y1), (x0 + w * .84, y0 + h * .58), (x0 + w * .97, y0 + h * .58), (x0 + w * .97, y1)], fill=(30, 42, 70))
    cv.line([x0 + w * .10, y0 + h * .30, x0 + w * .55, y0 + h * .75], fill=(255, 120, 60), width=3)
    cv.line([x0 + w * .85, y0 + h * .18, x0 + w * .55, y0 + h * .70], fill=(255, 160, 80), width=3)
    cv.ellipse([x0 + w * .50, y0 + h * .62, x0 + w * .62, y0 + h * .78], fill=(255, 140, 40))
    cv.ellipse([x0 + w * .53, y0 + h * .66, x0 + w * .59, y0 + h * .74], fill=(255, 220, 90))


def paint_search_ship(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(SKY))
    cv.rectangle([x0, y0 + h * .58, x1, y1], fill=(28, 74, 110))
    cv.rectangle([x0 + w * .14, y0 + h * .38, x0 + w * .86, y0 + h * .58], fill=(240, 240, 240))
    cv.rectangle([x0 + w * .40, y0 + h * .22, x0 + w * .58, y0 + h * .38], fill=(200, 60, 50))
    cv.line([x0 + w * .48, y0 + h * .08, x0 + w * .48, y0 + h * .22], fill=(60, 60, 60), width=2)
    cv.ellipse([x0 + w * .42, y0 + h * .62, x0 + w * .58, y0 + h * .80], fill=(255, 220, 90))
    cv.arc([x0 + w * .36, y0 + h * .55, x0 + w * .64, y0 + h * .88], 0, 180, fill=(255, 220, 90), width=2)
    cv.arc([x0 + w * .30, y0 + h * .48, x0 + w * .70, y0 + h * .95], 0, 180, fill=(255, 220, 90), width=2)
    for wx in range(4):
        cv.arc([x0 + w * (.05 + wx * .22), y0 + h * .78, x0 + w * (.18 + wx * .22), y0 + h * .95], 200, 340, fill=(180, 210, 230), width=2)


def paint_wallst(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(16, 28, 52))
    # rising chart
    pts = [(x0 + w * .06, y0 + h * .78), (x0 + w * .22, y0 + h * .66), (x0 + w * .36, y0 + h * .70),
           (x0 + w * .52, y0 + h * .52), (x0 + w * .68, y0 + h * .56), (x0 + w * .84, y0 + h * .34),
           (x0 + w * .96, y0 + h * .22)]
    cv.line(pts, fill=(90, 200, 120), width=3)
    cv.polygon(pts + [(x0 + w * .96, y1), (x0 + w * .06, y1)], fill=(90, 200, 120, 60))
    # clock
    cv.ellipse([x0 + w * .58, y0 + h * .08, x0 + w * .92, y0 + h * .46], fill=(245, 240, 210), outline=GOLD, width=2)
    cv.line([x0 + w * .75, y0 + h * .27, x0 + w * .75, y0 + h * .14], fill=NAVY, width=2)
    cv.line([x0 + w * .75, y0 + h * .27, x0 + w * .85, y0 + h * .27], fill=NAVY, width=2)
    cv.text((x0 + w * .08, y0 + h * .08), "23h", font=SANS_B(16), fill=GOLD_L)
    cv.text((x0 + w * .08, y0 + h * .30), "5 DAYS", font=SANS_B(11), fill=(255, 255, 255))


def paint_plant(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(30, 34, 52))
    for sx, sy in [(0.15, 0.12), (0.45, 0.08), (0.75, 0.15)]:
        cv.ellipse([x0 + w * sx, y0 + h * sy, x0 + w * sx + 3, y0 + h * sy + 3], fill=(255, 255, 255))
    # plant blocks + chimneys
    cv.rectangle([x0 + w * .08, y0 + h * .55, x0 + w * .42, y0 + h * .82], fill=(120, 110, 100))
    cv.rectangle([x0 + w * .48, y0 + h * .62, x0 + w * .78, y0 + h * .82], fill=(100, 92, 84))
    cv.rectangle([x0 + w * .14, y0 + h * .30, x0 + w * .20, y0 + h * .55], fill=(150, 140, 130))
    cv.rectangle([x0 + w * .60, y0 + h * .38, x0 + w * .66, y0 + h * .62], fill=(150, 140, 130))
    # fire + smoke
    cv.ellipse([x0 + w * .30, y0 + h * .36, x0 + w * .52, y0 + h * .58], fill=(255, 150, 40))
    cv.ellipse([x0 + w * .36, y0 + h * .42, x0 + w * .46, y0 + h * .54], fill=(255, 220, 90))
    cv.ellipse([x0 + w * .55, y0 + h * .18, x0 + w * .72, y0 + h * .36], fill=(120, 120, 120))
    cv.ellipse([x0 + w * .68, y0 + h * .08, x0 + w * .82, y0 + h * .24], fill=(160, 160, 160))
    # drone
    cv.ellipse([x0 + w * .80, y0 + h * .42, x0 + w * .90, y0 + h * .52], fill=(220, 220, 220))
    cv.line([x0 + w * .78, y0 + h * .44, x0 + w * .92, y0 + h * .44], fill=(220, 220, 220), width=2)


def paint_cannon(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(SKY))
    cv.rectangle([x0, y0 + h * .60, x1, y1], fill=(32, 84, 120))
    # Philippine ship (white, left)
    cv.rectangle([x0 + w * .06, y0 + h * .44, x0 + w * .44, y0 + h * .60], fill=(240, 240, 240))
    cv.rectangle([x0 + w * .16, y0 + h * .32, x0 + w * .30, y0 + h * .44], fill=(200, 60, 50))
    # Chinese ship (grey, right)
    cv.rectangle([x0 + w * .58, y0 + h * .48, x0 + w * .94, y0 + h * .64], fill=(70, 95, 125))
    cv.rectangle([x0 + w * .68, y0 + h * .38, x0 + w * .80, y0 + h * .48], fill=(50, 75, 100))
    # water cannon arc
    for t in range(9):
        fx = 0.58 + t * 0.03
        fy = 0.44 - t * 0.015 + t * t * 0.004
        cv.ellipse([x0 + w * fx, y0 + h * fy, x0 + w * fx + 4, y0 + h * fy + 4], fill=(200, 225, 245))
    for wx in range(3):
        cv.arc([x0 + w * (.10 + wx * .30), y0 + h * .80, x0 + w * (.24 + wx * .30), y0 + h * .96], 200, 340, fill=(180, 210, 230), width=2)


def paint_tents(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(120, 130, 140))
    cv.rectangle([x0, y0 + h * .55, x1, y1], fill=(110, 95, 70))
    # rows of white tents, some tilted / flooded
    for i, (tx, ty, tw) in enumerate([(0.04, 0.30, 0.24), (0.32, 0.34, 0.24), (0.60, 0.28, 0.24),
                                      (0.16, 0.52, 0.26), (0.50, 0.55, 0.26)]):
        cv.polygon([(x0 + w * tx, y0 + h * (ty + 0.22)), (x0 + w * (tx + tw / 2), y0 + h * ty),
                    (x0 + w * (tx + tw), y0 + h * (ty + 0.22))], fill=(240, 240, 235))
        cv.rectangle([x0 + w * tx, y0 + h * (ty + 0.22), x0 + w * (tx + tw), y0 + h * (ty + 0.30)], fill=(220, 220, 210))
    # flood water
    cv.rectangle([x0, y0 + h * .82, x1, y1], fill=(90, 110, 140))
    for wx in range(4):
        cv.arc([x0 + w * (.05 + wx * .24), y0 + h * .84, x0 + w * (.17 + wx * .24), y0 + h * .98], 200, 340, fill=(160, 190, 220), width=2)
    # rain
    for rx in range(6):
        cv.line([x0 + w * (.08 + rx * .16), y0 + h * .06, x0 + w * (.06 + rx * .16), y0 + h * .20], fill=(200, 210, 220), width=2)


def paint_storm(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(70, 78, 92))
    cv.rectangle([x0, y0 + h * .78, x1, y1], fill=(90, 110, 70))
    # storm cloud
    cv.ellipse([x0 + w * .10, y0 + h * .10, x0 + w * .42, y0 + h * .38], fill=(50, 55, 68))
    cv.ellipse([x0 + w * .32, y0 + h * .04, x0 + w * .66, y0 + h * .34], fill=(60, 65, 80))
    cv.ellipse([x0 + w * .58, y0 + h * .12, x0 + w * .88, y0 + h * .38], fill=(50, 55, 68))
    # tornado funnel
    cv.polygon([(x0 + w * .42, y0 + h * .36), (x0 + w * .62, y0 + h * .36),
                (x0 + w * .54, y0 + h * .78), (x0 + w * .48, y0 + h * .78)], fill=(200, 205, 215))
    cv.polygon([(x0 + w * .44, y0 + h * .44), (x0 + w * .60, y0 + h * .44),
                (x0 + w * .56, y0 + h * .70), (x0 + w * .48, y0 + h * .70)], fill=(170, 178, 190))
    # rain streaks
    for rx in range(5):
        cv.line([x0 + w * (.06 + rx * .18), y0 + h * .44, x0 + w * (.04 + rx * .18), y0 + h * .62], fill=(160, 175, 195), width=2)
    # lightning
    cv.polygon([(x0 + w * .78, y0 + h * .40), (x0 + w * .72, y0 + h * .56), (x0 + w * .78, y0 + h * .56),
                (x0 + w * .70, y0 + h * .74), (x0 + w * .80, y0 + h * .52), (x0 + w * .74, y0 + h * .52)], fill=(255, 230, 90))


def paint_convoy(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(SKY))
    cv.rectangle([x0, y0 + h * .72, x1, y1], fill=(120, 120, 100))
    # basilica
    cv.rectangle([x0 + w * .58, y0 + h * .30, x0 + w * .94, y0 + h * .72], fill=(235, 228, 210))
    cv.polygon([(x0 + w * .58, y0 + h * .30), (x0 + w * .76, y0 + h * .14), (x0 + w * .94, y0 + h * .30)], fill=(200, 60, 50))
    cv.rectangle([x0 + w * .72, y0 + h * .52, x0 + w * .80, y0 + h * .72], fill=(90, 70, 50))
    cv.line([x0 + w * .76, y0 + h * .06, x0 + w * .76, y0 + h * .14], fill=(90, 70, 50), width=2)
    # convoy cars
    for i, col in enumerate([(40, 40, 40), (200, 60, 50), (240, 240, 240)]):
        bx = x0 + w * (.04 + i * .18)
        cv.rectangle([bx, y0 + h * .56, bx + w * .15, y0 + h * .68], fill=col)
        cv.rectangle([bx + w * .03, y0 + h * .48, bx + w * .12, y0 + h * .56], fill=col)
        cv.ellipse([bx + w * .02, y0 + h * .66, bx + w * .05, y0 + h * .72], fill=(20, 20, 20))
        cv.ellipse([bx + w * .10, y0 + h * .66, bx + w * .13, y0 + h * .72], fill=(20, 20, 20))
    # stones in the air
    for sx, sy in [(0.30, 0.30), (0.38, 0.22), (0.46, 0.32)]:
        cv.ellipse([x0 + w * sx, y0 + h * sy, x0 + w * sx + 5, y0 + h * sy + 5], fill=(60, 60, 60))


def paint_padlock(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(24, 30, 46))
    # circuit traces
    for ty in [0.18, 0.38, 0.62, 0.82]:
        cv.line([x0 + w * .06, y0 + h * ty, x0 + w * .94, y0 + h * ty], fill=(60, 90, 140), width=1)
    for tx in [0.12, 0.88]:
        cv.line([x0 + w * tx, y0 + h * .10, x0 + w * tx, y0 + h * .90], fill=(60, 90, 140), width=1)
    # padlock
    cv.arc([x0 + w * .34, y0 + h * .14, x0 + w * .66, y0 + h * .52], 180, 360, fill=GOLD_L, width=5)
    cv.rounded_rectangle([x0 + w * .28, y0 + h * .44, x0 + w * .72, y0 + h * .82], radius=6, fill=GOLD)
    cv.ellipse([x0 + w * .45, y0 + h * .54, x0 + w * .55, y0 + h * .66], fill=NAVY)
    cv.rectangle([x0 + w * .47, y0 + h * .64, x0 + w * .53, y0 + h * .76], fill=NAVY)
    # crack
    cv.line([x0 + w * .58, y0 + h * .44, x0 + w * .52, y0 + h * .58, x0 + w * .60, y0 + h * .70], fill=RED, width=2)


def paint_satellite(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(12, 16, 34))
    for sx, sy in [(0.1, 0.12), (0.28, 0.22), (0.5, 0.08), (0.72, 0.18), (0.9, 0.10), (0.4, 0.3)]:
        cv.ellipse([x0 + w * sx, y0 + h * sy, x0 + w * sx + 3, y0 + h * sy + 3], fill=(255, 255, 255))
    # earth curve at bottom (kept inside the scene box)
    cv.ellipse([x0 - w * .2, y0 + h * .80, x1 + w * .2, y0 + h * 1.04], fill=(40, 90, 140))
    # satellite
    cv.rectangle([x0 + w * .58, y0 + h * .22, x0 + w * .78, y0 + h * .38], fill=(200, 200, 210))
    cv.rectangle([x0 + w * .40, y0 + h * .26, x0 + w * .58, y0 + h * .34], fill=(40, 90, 160))
    cv.rectangle([x0 + w * .78, y0 + h * .26, x0 + w * .96, y0 + h * .34], fill=(40, 90, 160))
    # fired projectile + trail down to missile
    cv.line([x0 + w * .68, y0 + h * .38, x0 + w * .44, y0 + h * .72], fill=(255, 160, 60), width=3)
    cv.ellipse([x0 + w * .40, y0 + h * .68, x0 + w * .48, y0 + h * .78], fill=(255, 220, 90))
    # missile rising from earth
    cv.polygon([(x0 + w * .18, y0 + h * .86), (x0 + w * .22, y0 + h * .70), (x0 + w * .26, y0 + h * .86)], fill=(220, 220, 220))
    cv.ellipse([x0 + w * .16, y0 + h * .84, x0 + w * .28, y0 + h * .94], fill=(255, 150, 40))


def paint_chess(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(52, 40, 28))
    # wide short board: 8 squares across, 2 rows high, sized to the box
    cell = min(w * .62 / 8, h * .72 / 2)
    bx0, by0 = x0 + w * .06, y0 + h * .14
    for r in range(2):
        for c in range(8):
            col = (240, 230, 210) if (r + c) % 2 == 0 else (60, 45, 30)
            cv.rectangle([bx0 + c * cell, by0 + r * cell, bx0 + (c + 1) * cell, by0 + (r + 1) * cell], fill=col)
    # white king on a light square, black queen on a dark square
    kx, ky = bx0 + 1.5 * cell, by0 + 0.5 * cell
    cv.ellipse([kx - cell * .32, ky - cell * .32, kx + cell * .32, ky + cell * .32], fill=(255, 255, 255))
    cv.rectangle([kx - cell * .18, ky, kx + cell * .18, ky + cell * .45], fill=(255, 255, 255))
    qx, qy = bx0 + 5.5 * cell, by0 + 1.5 * cell
    cv.ellipse([qx - cell * .32, qy - cell * .32, qx + cell * .32, qy + cell * .32], fill=(20, 20, 20))
    cv.rectangle([qx - cell * .18, qy, qx + cell * .18, qy + cell * .45], fill=(20, 20, 20))
    cv.text((bx0 + 8.6 * cell, by0 + cell * .35), "5½–3½", font=SANS_B(11), fill=GOLD_L)


def paint_f1car(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(30, 30, 60))
    cv.ellipse([x0 + w * .68, y0 + h * .10, x0 + w * .92, y0 + h * .38], fill=(245, 222, 160))
    cv.rectangle([x0, y0 + h * .62, x1, y1], fill=(60, 60, 60))
    cv.rectangle([x0, y0 + h * .62, x1, y0 + h * .68], fill=(255, 255, 255))
    cv.polygon([(x0 + w * .10, y0 + h * .55), (x0 + w * .30, y0 + h * .45), (x0 + w * .68, y0 + h * .48),
                (x0 + w * .86, y0 + h * .58), (x0 + w * .86, y0 + h * .66), (x0 + w * .10, y0 + h * .66)], fill=(200, 30, 40))
    cv.ellipse([x0 + w * .22, y0 + h * .60, x0 + w * .34, y0 + h * .74], fill=(20, 20, 20))
    cv.ellipse([x0 + w * .68, y0 + h * .60, x0 + w * .80, y0 + h * .74], fill=(20, 20, 20))
    cv.rectangle([x0 + w * .36, y0 + h * .50, x0 + w * .52, y0 + h * .58], fill=(20, 20, 20))
    for i in range(4):
        col = (255, 255, 255) if i % 2 == 0 else (20, 20, 20)
        cv.rectangle([x0 + w * (.02 + (i % 2) * .05), y0 + h * (.05 + (i // 2) * .08),
                      x0 + w * (.07 + (i % 2) * .05), y0 + h * (.13 + (i // 2) * .08)], fill=col)


def paint_mine(x0, y0, x1, y1):
    w, h, cx, cy = _box(x0, y0, x1, y1)
    cv.rectangle([x0, y0, x1, y1], fill=(233, 196, 130))
    cv.polygon([(x0, y1), (x0 + w * .28, y0 + h * .42), (x0 + w * .55, y1)], fill=(176, 124, 66))
    cv.polygon([(x0 + w * .45, y1), (x0 + w * .72, y0 + h * .30), (x1, y1)], fill=(150, 102, 52))
    cv.ellipse([x0 + w * .62, y0 + h * .12, x0 + w * .80, y0 + h * .34], fill=(245, 222, 160))
    cv.rectangle([x0 + w * .18, y0 + h * .62, x0 + w * .42, y0 + h * .78], fill=(90, 60, 30))
    cv.rectangle([x0 + w * .22, y0 + h * .55, x0 + w * .34, y0 + h * .64], fill=(120, 84, 44))
    cv.ellipse([x0 + w * .20, y0 + h * .72, x0 + w * .26, y0 + h * .80], fill=(30, 30, 30))
    cv.ellipse([x0 + w * .36, y0 + h * .72, x0 + w * .42, y0 + h * .80], fill=(30, 30, 30))
    cv.polygon([(x0 + w * .55, y1), (x0 + w * .68, y0 + h * .55), (x0 + w * .82, y1)], fill=(120, 84, 44))


SCENES = {"hormuz": paint_hormuz, "knesset": paint_knesset, "flood": paint_flood,
          "gaza": paint_gaza_tower, "marbles": paint_marbles, "kyiv": paint_kyiv,
          "ship": paint_search_ship, "wallst": paint_wallst, "plant": paint_plant,
          "cannon": paint_cannon, "tents": paint_tents, "storm": paint_storm,
          "convoy": paint_convoy, "padlock": paint_padlock, "satellite": paint_satellite,
          "chess": paint_chess, "f1": paint_f1car, "mine": paint_mine}


# ------------------------------------------------------------------ content
HEROES = [
    dict(scene="hormuz", no="1", tag="MIDDLE EAST · STRAIT OF HORMUZ",
         head="Iran says five tankers ablaze in Hormuz",
         body="IRGC says five tankers were hit for 'unauthorised routes'. UKMTO logged four attacks off Fujairah; Desh Viraat hit at 04:56 GMT, crew safe.",
         why="WHY IT MATTERS: A fifth of the world's oil sails through this strait — and no one has named the five ships.",
         src="IRGC via Al Jazeera · UKMTO", badge="CLAIM"),
    dict(scene="knesset", no="2", tag="MIDDLE EAST · ISRAEL",
         head="Eisenkot's midnight deadline to oust Netanyahu",
         body="His mandate ends at 23:59 tonight. Six of Bennett's MKs joined his Yashar: 27 seats, level with Likud. He needs 61 — or an emergency minority government, or 14 more days.",
         why="WHY IT MATTERS: Netanyahu's rule is on the line; a failed vote means elections within about 90 days.",
         src="Reuters · AP · ToI", badge="TODAY"),
    dict(scene="flood", no="3", tag="EUROPE · PORTUGAL",
         head="Floods sweep cars through Azores streets",
         body="Torrential rain swamped São Miguel: 13 lightly injured, 23 homeless, 102 incidents, €2m+ damage to roads and bridges.",
         why="WHY IT MATTERS: Cars swept away piled into makeshift dams that raised the water higher still.",
         src="Al Jazeera · Civil Protection", badge="CONFIRMED"),
]

PICTURED = [
    ("gaza", "4", "Israel says Hamas military chief killed",
     "Fifth wing chief since Oct 2023, killed in an overnight Gaza City strike; 4 dead, 9 hurt.", "CONFIRMED", "Reuters · IDF"),
    ("marbles", "5", "Barrow stretches his lead as Gambia counts",
     "Barrow 164,694 votes (49.9%), Darboe 92,204; 64.15% in at 10:00 GMT. Result due tonight.", "REPORTED", "IEC · Alkamba Times"),
    ("kyiv", "6", "Kyiv hit by 123 drones and 25 missiles",
     "Overnight barrage kills 12+ across Ukraine; ballistic missiles hit Kyiv and the Kaniv dam.", "REPORTED", "Zelenskyy · Euronews"),
    ("ship", "7", "MH370 search resumes after 12 years",
     "Ocean Infinity restarts the seabed hunt for the jet that vanished with 239 aboard.", "CONFIRMED", "Reuters"),
    ("wallst", "8", "Wall Street goes 23 hours tonight",
     "Nasdaq and four exchanges trade 23 hours a day from 21:00 ET; a one-hour pause each night.", "OFFICIAL", "Nasdaq · Reuters"),
    ("plant", "9", "Drones strike missile-fuel plant in Tver",
     "Redkino plant hit overnight; fire out, no injuries. Kyiv says it makes cruise-missile fuel.", "REPORTED", "Reuters · Kyiv Independent"),
    ("cannon", "10", "Water-cannon clash in South China Sea",
     "CCG-4304 fired twice at BRP Teresa Magbanua and crossed its bow 11 times; the US condemns it.", "CONFIRMED", "Reuters · PCG"),
    ("tents", "11", "Storms flood 103,630 tents in Gaza",
     "Three winter storms hit 36,816 displaced families — more than 220,000 people in all.", "REPORTED", "Gaza Media Office"),
    ("padlock", "12", "AI models found flaws in internet crypto",
     "Unreleased models found weaknesses in internet crypto maths; NSA urges a post-quantum shift.", "CONFIRMED", "Anthropic · OpenAI"),
    ("satellite", "13", "China fired a weapon from orbit",
     "A satellite shot at a missile in an October test; Adm. Paparo: 'brazen' — 'the veil is removed'.", "OFFICIAL", "Reuters"),
    ("chess", "14", "Gukesh must win Game 10 today",
     "Sindarov leads 5½–3½; Game 10 at 14:00 UTC, Gukesh has White. First to 7½ takes the crown.", "TODAY", "FIDE · Chess.com"),
    ("f1", "15", "F1 finale today: Hadjar on maiden pole",
     "Abu Dhabi GP, lights out 13:00 UTC; Antonelli is already champion, Hadjar hunts a first win.", "TODAY", "F1"),
]

ALSO = [
    ("16", "Fort Hood gunman executed by firing squad (Sat)", "AP"),
    ("17", "Fujian tunnel fire kills 26; bus trapped by smoke (Fri)", "CCTV"),
    ("18", "US probes F-16 loss near Hormuz as friendly fire", "CNN"),
    ("19", "Two Ebola drivers killed in Congo; outbreak toll 6,025", "WHO"),
    ("20", "Odisha hooch tragedy toll rises to 37; 96 in hospital", "ToI"),
    ("21", "India: Lok Sabha set to grow to 850 seats", "AP"),
    ("22", "WBBL: Sixers win final by one wicket, one ball", "Cricinfo"),
    ("23", "Georgia beats Texas 34–17, third straight SEC title", "AP"),
    ("24", "Ladakh polls: Congress 33 seats, BJP 10; 227,642 votes", "ToI"),
    ("25", "Doha Forum closes: 6,750 from 126 nations", "Doha Forum"),
    ("26", "Senkaku: China drives off Japanese boat, second day", "Reuters"),
    ("27", "Houthis fire missile at Saudi port; Riyadh downs two drones", "Arab News"),
    ("28", "Trump renews 300% tariff threat at Reagan Forum", "Reagan Forum"),
    ("29", "RBI: Sensex +430 to 83,797 after 50bp hike to 6.00%", "ToI"),
    ("30", "Fed decision due Wednesday 9 Dec", "Reuters"),
    ("31", "F2: Dunne champion as title rival Tsolov crashes", "F1"),
    ("32", "Machado convoy stoned en route to Coromoto shrine (Sat)", "Reuters"),
    ("33", "Tornado threat Level 3 for the US South today", "NWS"),
    ("34", "Reko Diq siege ends; 8 hostages dead, mine shut (Fri–Sat)", "AP"),
]

NUMBERS = [("5", "TANKERS ABLAZE\nIRGC CLAIM"),
           ("164,694", "VOTES FOR BARROW\n64% OF GAMBIA IN"),
           ("103,630", "TENTS FLOODED\nIN GAZA STORMS"),
           ("26", "KILLED IN FUJIAN\nTUNNEL FIRE"),
           ("13", "INJURED IN AZORES\nFLOODS"),
           ("239", "SOULS ABOARD MH370\nSEARCH RESUMES")]

TIMELINE = [("00:01", "IRGC tanker claim"), ("04:56", "Desh Viraat hit"),
            ("08:04", "Hamas chief killed"), ("10:00", "Gambia 64% in"),
            ("13:00", "F1 lights out"), ("14:00", "Chess Game 10"),
            ("21:59", "Eisenkot due"), ("02:00 Mon", "Wall St 23h")]

REGION_CHIPS = ["Middle East 8", "N. America 6", "S. Asia 5", "Europe 4",
                "E. Asia 3", "Global 2", "W. Africa 1", "C. Africa 1",
                "S. America 1", "Space 1", "Gulf 1", "Oceania 1"]


# ------------------------------------------------------------------ masthead
cv.rectangle([0, 0, PAGE, 84], fill=NAVY)
cv.rectangle([0, 82, PAGE, 84], fill=GOLD)
cv.text((16, 8), "THE WORLD IN ONE DAY", font=SANS_B(14), fill=GOLD_L)
cv.text((16, 26), "Sunday 6 December 2026", font=SERIF_B(40), fill=(255, 255, 255))
# stat box, top right
bx0, by0, bx1, by1 = PAGE - 216, 10, PAGE - 12, 74
cv.rounded_rectangle([bx0, by0, bx1, by1], radius=6, outline=GOLD, width=2)
cv.text((bx0 + 12, by0 + 6), "34", font=SERIF_B(28), fill=GOLD_L)
tw = cv.textlength("DATED STORIES", font=SANS_B(11))
cv.text((bx0 + 52, by0 + 10), "DATED STORIES", font=SANS_B(11), fill=(255, 255, 255))
cv.text((bx0 + 52, by0 + 28), "12 REGIONS · 15 SCENES", font=SANS_B(10), fill=(200, 210, 230))
cv.text((bx0 + 12, by0 + 44), "MIDDAY EDITION — BUILT 12:30 UTC", font=SANS(8), fill=(200, 210, 230))

# timeline strip under the masthead
cv.rectangle([0, 84, PAGE, 108], fill=NAVY2)
tx = 12
for t, lab in TIMELINE:
    cv.text((tx, 90), t, font=SANS_B(10), fill=GOLD_L)
    tx += cv.textlength(t, font=SANS_B(10)) + 5
    cv.text((tx, 90), lab, font=SANS(10), fill=(255, 255, 255))
    tx += cv.textlength(lab, font=SANS(10)) + 10
    if t != TIMELINE[-1][0]:
        cv.text((tx - 6, 90), "·", font=SANS_B(10), fill=(150, 165, 190))

# red subhead
cv.rectangle([0, 108, PAGE, 132], fill=RED)
cv.text((16, 115), "HORMUZ TANKERS ABLAZE  ·  EISENKOT'S MIDNIGHT DEADLINE  ·  AZORES FLOODS SWEEP CARS  ·  HAMAS CHIEF KILLED  ·  GAMBIA 64% IN",
        font=SANS_B(12), fill=(255, 255, 255))

# numbers strip
cw = PAGE // 6
for i, (num, lab) in enumerate(NUMBERS):
    x = i * cw
    if i:
        cv.line([x, 138, x, 168], fill=LINEC, width=1)
    nw = cv.textlength(num, font=SERIF_B(24))
    cv.text((x + (cw - nw) / 2, 136), num, font=SERIF_B(24), fill=NAVY)
    for j, ln in enumerate(lab.split("\n")):
        lw = cv.textlength(ln, font=SANS_B(8))
        cv.text((x + (cw - lw) / 2, 162 + j * 10), ln, font=SANS_B(8), fill=MUTE)
cv.line([0, 178, PAGE, 178], fill=LINEC, width=1)

# ------------------------------------------------------------------ heroes
hy, hh = 184, 236
hw = (PAGE - 16 - 20) // 3
for i, hero in enumerate(HEROES):
    x = 8 + i * (hw + 10)
    cv.rectangle([x, hy, x + hw, hy + hh], outline=LINEC, width=1, fill=(255, 255, 255))
    SCENES[hero["scene"]](x + 1, hy + 1, x + hw - 1, hy + 105)
    pill(x + hw - 34, hy + 6, hero["no"], RED, size=12)
    y = hy + 110
    cv.text((x + 8, y), hero["tag"], font=SANS_B(8), fill=RED)
    y += 12
    y = para(x + 8, y, hero["head"], SERIF_B(15), hw - 16, INK, leading=18, limit=2)
    y = para(x + 8, y + 2, hero["body"], SANS(10), hw - 16, (60, 58, 52), leading=12, limit=3)
    y = para(x + 8, y + 3, hero["why"], SANS(9), hw - 16, RED, leading=11, limit=2)
    how_sure(x + 8, hy + hh - 18, hero["badge"])
    sw = cv.textlength(hero["src"], font=SANS(9))
    cv.text((x + hw - 8 - sw, hy + hh - 16), hero["src"], font=SANS(9), fill=MUTE)

# ------------------------------------------------------------------ pictured
py0 = 428
cv.text((8, py0), "PICTURED — 12 MORE STORIES FROM SUNDAY", font=SANS_B(12), fill=NAVY)
cv.line([8, py0 + 16, PAGE - 8, py0 + 16], fill=NAVY, width=1)
ph, pw = 140, (PAGE - 16 - 5 * 6) // 6
for i, (kind, no, head, body, bd, src) in enumerate(PICTURED):
    r, c = divmod(i, 6)
    x = 8 + c * (pw + 6)
    y = py0 + 22 + r * (ph + 4)
    cv.rectangle([x, y, x + pw, y + ph], outline=LINEC, width=1, fill=(255, 255, 255))
    SCENES[kind](x + 1, y + 1, x + pw - 1, y + 61)
    pill(x + pw - 26, y + 4, no, NAVY, size=10)
    ty = y + 64
    ty = para(x + 5, ty, head, SANS_B(11), pw - 10, INK, leading=12, limit=2)
    ty = para(x + 5, ty + 1, body, SANS(9), pw - 10, (60, 58, 52), leading=10, limit=3)
    how_sure(x + 5, y + ph - 16, bd, h=14)
    sw = cv.textlength(src, font=SANS(8))
    cv.text((x + pw - 5 - sw, y + ph - 14), src, font=SANS(8), fill=MUTE)

# ------------------------------------------------------------------ map + ALSO
my0 = py0 + 22 + 2 * ph + 1 * 4 + 8
cv.text((8, my0), "THE WORLD AT A GLANCE", font=SANS_B(12), fill=NAVY)
cv.text((336, my0), "ALSO ON SUNDAY — 19 MORE", font=SANS_B(12), fill=NAVY)
cv.line([8, my0 + 16, PAGE - 8, my0 + 16], fill=NAVY, width=1)
my = my0 + 20
map_h = 120
cv.rectangle([8, my, 326, my + map_h], fill=SEA)
# simplified continents
cv.polygon([(22, my + 26), (58, my + 16), (92, my + 28), (84, my + 58), (56, my + 74), (28, my + 54)], fill=LAND)   # N America
cv.polygon([(96, my + 62), (122, my + 58), (134, my + 78), (118, my + 100), (100, my + 88)], fill=LAND)              # S America
cv.polygon([(150, my + 20), (178, my + 12), (196, my + 26), (186, my + 42), (162, my + 44)], fill=LAND)              # Europe
cv.polygon([(158, my + 48), (186, my + 44), (204, my + 62), (192, my + 88), (168, my + 86), (156, my + 66)], fill=LAND)  # Africa
cv.polygon([(200, my + 16), (262, my + 10), (300, my + 26), (288, my + 52), (248, my + 58), (208, my + 44)], fill=LAND)  # Asia
cv.polygon([(272, my + 76), (300, my + 74), (308, my + 88), (286, my + 96)], fill=LAND)                              # Oceania
PINS = [(125, 32, "3"), (150, 58, "5"), (180, 24, "6"), (265, 85, "7"),
        (190, 16, "9"), (282, 44, "10"), (55, 38, "33"), (100, 72, "32"),
        (168, 30, "14"), (245, 48, "34"), (215, 56, "15")]
for px, pyy, lab in PINS:
    px, pyy = px + 8, pyy + my
    cv.ellipse([px - 7, pyy - 7, px + 7, pyy + 7], fill=RED, outline=(255, 255, 255), width=1)
    lw = cv.textlength(lab, font=SANS_B(8))
    cv.text((px - lw / 2, pyy - 6), lab, font=SANS_B(8), fill=(255, 255, 255))
# Middle East zoom inset
zx0, zy0, zx1, zy1 = 236, my + 62, 322, my + map_h - 4
cv.rectangle([zx0, zy0, zx1, zy1], fill=(255, 255, 255), outline=NAVY, width=1)
cv.text((zx0 + 4, zy0 + 2), "MIDDLE EAST", font=SANS_B(7), fill=NAVY)
for j, (jx, jy, jl) in enumerate([(10, 20, "1"), (24, 14, "2"), (38, 26, "4"), (50, 30, "11"), (62, 16, "15"), (74, 24, "18")]):
    cv.ellipse([zx0 + jx - 5, zy0 + jy - 5, zx0 + jx + 5, zy0 + jy + 5], fill=RED, outline=(255, 255, 255), width=1)
    lw = cv.textlength(jl, font=SANS_B(7))
    cv.text((zx0 + jx - lw / 2, zy0 + jy - 5), jl, font=SANS_B(7), fill=(255, 255, 255))
cv.text((10, my + map_h - 13), "PINS = STORY NOS.", font=SANS_B(8), fill=NAVY)

ax = 336
for i, (no, txt, src) in enumerate(ALSO):
    col, row = divmod(i, 10)
    x = ax + col * 344
    y = my + row * 12
    cv.text((x, y), no + ".", font=SANS_B(9), fill=RED)
    cv.text((x + 20, y), txt, font=SANS(9), fill=INK)
    tw = cv.textlength(txt, font=SANS(9))
    cv.text((x + 20 + tw + 5, y + 1), src, font=SANS(8), fill=MUTE)

# ------------------------------------------------------------------ regions
ry = my + map_h + 8
cv.text((8, ry), "REGIONS:", font=SANS_B(10), fill=NAVY)
rx = 80
for rg in REGION_CHIPS:
    rx += pill(rx, ry - 2, rg, NAVY2, size=9) + 5

# ------------------------------------------------------------------ footer
fy = ry + 24
cv.text((8, fy), "DATE CHECK — Built 12:30 UTC 6 Dec 2026 from reporting published on 6 Dec. F1, chess, the Gambia declaration,",
        font=SANS(9), fill=(60, 58, 52))
cv.text((8, fy + 12), "Eisenkot's deadline and Wall Street's 23-hour open are TODAY's agenda — outcomes pending, not results.",
        font=SANS(9), fill=(60, 58, 52))
fy += 28
cv.text((8, fy), "REPORTED ON 6 DEC, HAPPENED EARLIER: Fujian fire (Fri) · Fort Hood (Sat) · Reko Diq siege (Fri–Sat) · WBBL final (Sat) · RBI move (Fri) · Georgia SEC (Sat) · Machado (Sat).",
        font=SANS(9), fill=(60, 58, 52))
fy += 14
cv.text((8, fy), "LEFT OUT, NOT 6 DEC: Kyiv embassy hit (3 Dec) · Türkiye quake (3 Dec) · UAE quits Sudan Quad (2 Dec) · Epstein vote (2 Dec) · Cyprus vote 24 May. Sri Lanka 355 NOT used (DMC 1 Dec 2025).",
        font=SANS_B(9), fill=RED)
fy += 16
cv.line([8, fy, PAGE - 8, fy], fill=LINEC, width=1)
fy += 6
cv.text((8, fy), "HOW SURE: OFFICIAL = government / institution statement · CONFIRMED = two independent reports · REPORTED = one trusted report · CLAIM = one side alleges, not verified · TODAY = scheduled, outcome pending",
        font=SANS(9), fill=(60, 58, 52))
fy += 13
cv.text((8, fy), "Sources: Al Jazeera · Reuters · AP · BBC · Times of India · NWS / SPC · FIDE · F1 · WHO · Nasdaq · IEC · UKMTO · Doha Forum. All drawings original, made in code — no photos.",
        font=SANS(8), fill=MUTE)

canvas.save("entry.png", optimize=True)
print("saved entry.png", canvas.size, "footer ends at y =", fy + 12)
