# Sunday 6 December 2026 — The World in One Day (news-image-20261206)
# Drawn fresh by hand in this build session with PIL + DejaVu fonts.
# No photographs, no copied image, no network, no clock.
# Renders entry.png 1024x1024, deterministic.

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu/"

def f(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: f("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: f("DejaVuSerif.ttf", s)
SANS_B = lambda s: f("DejaVuSans-Bold.ttf", s)
SANS = lambda s: f("DejaVuSans.ttf", s)

NAVY = (15, 35, 64)
NAVY2 = (22, 52, 92)
GOLD = (201, 162, 39)
GOLD_L = (232, 196, 90)
PAPER = (247, 243, 234)
INK = (17, 17, 17)
MUTE = (90, 88, 80)
RED = (176, 30, 36)
RED_L = (214, 74, 74)
TEAL = (14, 110, 110)
LINE = (200, 192, 172)
SKY = (135, 178, 214)
SKY_D = (70, 110, 150)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")


def wrap(draw, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, font, maxw, fill, leading=None, max_lines=None):
    lines = wrap(draw, text, font, maxw)
    if max_lines:
        lines = lines[:max_lines]
    lh = leading or int(font.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def chip(draw, x, y, s, fill, fg=(255, 255, 255), font=None):
    font = font or SANS_B(11)
    w = draw.textlength(s, font=font) + 10
    draw.rounded_rectangle([x, y, x + w, y + 17], radius=8, fill=fill)
    draw.text((x + 5, y + 2), s, font=font, fill=fg)
    return w


def badge(draw, x, y, s):
    colors = {"OFFICIAL": (18, 90, 40), "CONFIRMED": (18, 90, 40),
              "REPORTED": (120, 74, 0), "CLAIM": (140, 30, 30),
              "TODAY": (14, 110, 110)}
    return chip(draw, x, y, s, colors.get(s, (90, 90, 90)), font=SANS_B(9))


# ---------------------------------------------------------------- scenes
def scene(draw, kind, x0, y0, x1, y1):
    """Simple flat drawn scene inside box (x0,y0)-(x1,y1)."""
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "mine":  # Reko Diq open pit, desert
        draw.rectangle([x0, y0, x1, y1], fill=(233, 196, 130))
        draw.polygon([(x0, y1), (x0 + w * .28, y0 + h * .42), (x0 + w * .55, y1)], fill=(176, 124, 66))
        draw.polygon([(x0 + w * .45, y1), (x0 + w * .72, y0 + h * .30), (x1, y1)], fill=(150, 102, 52))
        draw.ellipse([x0 + w * .62, y0 + h * .12, x0 + w * .80, y0 + h * .34], fill=(245, 222, 160))
        draw.rectangle([x0 + w * .18, y0 + h * .62, x0 + w * .42, y0 + h * .78], fill=(90, 60, 30))
        draw.rectangle([x0 + w * .22, y0 + h * .55, x0 + w * .34, y0 + h * .64], fill=(120, 84, 44))
        draw.ellipse([x0 + w * .20, y0 + h * .72, x0 + w * .26, y0 + h * .80], fill=(30, 30, 30))
        draw.ellipse([x0 + w * .36, y0 + h * .72, x0 + w * .42, y0 + h * .80], fill=(30, 30, 30))
        draw.polygon([(x0 + w * .55, y1), (x0 + w * .68, y0 + h * .55), (x0 + w * .82, y1)], fill=(120, 84, 44))
    elif kind == "ballot":  # Gambia marble vote: drum + marbles
        draw.rectangle([x0, y0, x1, y1], fill=(46, 120, 90))
        draw.rectangle([x0, y0 + h * .55, x1, y1], fill=(30, 84, 62))
        draw.ellipse([cx - w * .20, y0 + h * .18, cx + w * .20, y0 + h * .52], fill=(201, 162, 39))
        draw.ellipse([cx - w * .20, y0 + h * .30, cx + w * .20, y0 + h * .64], fill=(232, 196, 90))
        draw.rectangle([cx - w * .20, y0 + h * .34, cx + w * .20, y0 + h * .62], fill=(232, 196, 90))
        draw.ellipse([cx - w * .20, y0 + h * .52, cx + w * .20, y0 + h * .68], fill=(176, 30, 36))
        draw.ellipse([cx - w * .10, y0 + h * .05, cx - w * .02, y0 + h * .15], fill=(255, 255, 255))
        draw.ellipse([cx + w * .06, y0 + h * .10, cx + w * .14, y0 + h * .20], fill=(176, 30, 36))
        draw.ellipse([cx + w * .16, y0 + h * .02, cx + w * .24, y0 + h * .12], fill=(30, 60, 140))
    elif kind == "kyiv":  # Kyiv night skyline, missile trails, fire
        draw.rectangle([x0, y0, x1, y1], fill=(16, 24, 48))
        for sx, sy in [(0.12, 0.18), (0.3, 0.1), (0.5, 0.22), (0.7, 0.12), (0.88, 0.2)]:
            draw.ellipse([x0 + w * sx, y0 + h * sy, x0 + w * sx + 3, y0 + h * sy + 3], fill=(255, 255, 255))
        draw.polygon([(x0 + w * .05, y1), (x0 + w * .05, y0 + h * .55), (x0 + w * .18, y0 + h * .55), (x0 + w * .18, y1)], fill=(30, 42, 70))
        draw.polygon([(x0 + w * .22, y1), (x0 + w * .22, y0 + h * .40), (x0 + w * .30, y0 + h * .28), (x0 + w * .38, y0 + h * .40), (x0 + w * .38, y1)], fill=(38, 54, 88))
        draw.polygon([(x0 + w * .45, y1), (x0 + w * .45, y0 + h * .62), (x0 + w * .60, y0 + h * .62), (x0 + w * .60, y1)], fill=(30, 42, 70))
        draw.polygon([(x0 + w * .66, y1), (x0 + w * .66, y0 + h * .48), (x0 + w * .80, y0 + h * .48), (x0 + w * .80, y1)], fill=(38, 54, 88))
        draw.polygon([(x0 + w * .84, y1), (x0 + w * .84, y0 + h * .58), (x0 + w * .97, y0 + h * .58), (x0 + w * .97, y1)], fill=(30, 42, 70))
        for wx in range(5):
            draw.rectangle([x0 + w * (.48 + wx * .022), y0 + h * .68, x0 + w * (.49 + wx * .022), y0 + h * .76], fill=(232, 196, 90))
        draw.line([x0 + w * .10, y0 + h * .30, x0 + w * .55, y0 + h * .75], fill=(255, 120, 60), width=3)
        draw.line([x0 + w * .85, y0 + h * .18, x0 + w * .55, y0 + h * .70], fill=(255, 160, 80), width=3)
        draw.ellipse([x0 + w * .50, y0 + h * .62, x0 + w * .62, y0 + h * .78], fill=(255, 140, 40))
        draw.ellipse([x0 + w * .53, y0 + h * .66, x0 + w * .59, y0 + h * .74], fill=(255, 220, 90))
    elif kind == "tanker":  # Hormuz tanker + mine
        draw.rectangle([x0, y0, x1, y1], fill=(SKY))
        draw.rectangle([x0, y0 + h * .62, x1, y1], fill=(32, 84, 120))
        draw.rectangle([x0 + w * .10, y0 + h * .42, x0 + w * .78, y0 + h * .62], fill=(140, 40, 40))
        draw.rectangle([x0 + w * .55, y0 + h * .28, x0 + w * .68, y0 + h * .42], fill=(240, 240, 240))
        draw.ellipse([x0 + w * .82, y0 + h * .50, x0 + w * .90, y0 + h * .60], fill=(40, 40, 40))
        for i in range(4):
            draw.line([x0 + w * (.84 + i * .015), y0 + h * .48, x0 + w * (.84 + i * .015), y0 + h * .62], fill=(40, 40, 40), width=1)
        draw.ellipse([x0 + w * .20, y0 + h * .68, x0 + w * .30, y0 + h * .80], fill=(255, 220, 90))
        draw.ellipse([x0 + w * .23, y0 + h * .71, x0 + w * .27, y0 + h * .77], fill=(255, 140, 40))
    elif kind == "fort":  # Fort Hood gate, flag at half-mast
        draw.rectangle([x0, y0, x1, y1], fill=(SKY))
        draw.rectangle([x0, y0 + h * .70, x1, y1], fill=(110, 130, 90))
        draw.rectangle([x0 + w * .08, y0 + h * .45, x0 + w * .22, y0 + h * .72], fill=(120, 110, 100))
        draw.rectangle([x0 + w * .78, y0 + h * .45, x0 + w * .92, y0 + h * .72], fill=(120, 110, 100))
        draw.rectangle([x0 + w * .22, y0 + h * .50, x0 + w * .78, y0 + h * .60], fill=(90, 84, 76))
        draw.line([cx, y0 + h * .10, cx, y0 + h * .72], fill=(60, 60, 60), width=3)
        draw.polygon([(cx, y0 + h * .12), (cx + w * .22, y0 + h * .20), (cx, y0 + h * .28)], fill=(176, 30, 36))
        draw.rectangle([cx, y0 + h * .20, cx + w * .22, y0 + h * .24], fill=(255, 255, 255))
        draw.rectangle([cx, y0 + h * .24, cx + w * .22, y0 + h * .28], fill=(176, 30, 36))
    elif kind == "tunnel":  # Fujian tunnel mouth, smoke, bus
        draw.rectangle([x0, y0, x1, y1], fill=(90, 100, 90))
        draw.pieslice([x0 + w * .10, y0 + h * .15, x0 + w * .90, y1 + h * .30], 180, 360, fill=(30, 30, 30))
        draw.ellipse([x0 + w * .30, y0 + h * .30, x0 + w * .45, y0 + h * .48], fill=(255, 160, 40))
        draw.ellipse([x0 + w * .55, y0 + h * .22, x0 + w * .72, y0 + h * .42], fill=(120, 120, 120))
        draw.ellipse([x0 + w * .62, y0 + h * .10, x0 + w * .78, y0 + h * .28], fill=(160, 160, 160))
        draw.rectangle([x0 + w * .18, y0 + h * .60, x0 + w * .55, y0 + h * .82], fill=(240, 200, 60))
        for bx in range(3):
            draw.rectangle([x0 + w * (.22 + bx * .11), y0 + h * .64, x0 + w * (.29 + bx * .11), y0 + h * .72], fill=(40, 60, 90))
        draw.ellipse([x0 + w * .24, y0 + h * .80, x0 + w * .30, y0 + h * .88], fill=(20, 20, 20))
        draw.ellipse([x0 + w * .46, y0 + h * .80, x0 + w * .52, y0 + h * .88], fill=(20, 20, 20))
    elif kind == "gaza":  # Gaza City tower, strike flash
        draw.rectangle([x0, y0, x1, y1], fill=(214, 178, 140))
        draw.polygon([(x0 + w * .08, y1), (x0 + w * .08, y0 + h * .45), (x0 + w * .24, y0 + h * .45), (x0 + w * .24, y1)], fill=(150, 130, 110))
        draw.polygon([(x0 + w * .30, y1), (x0 + w * .30, y0 + h * .25), (x0 + w * .52, y0 + h * .25), (x0 + w * .52, y1)], fill=(120, 104, 88))
        draw.polygon([(x0 + w * .58, y1), (x0 + w * .58, y0 + h * .55), (x0 + w * .76, y0 + h * .55), (x0 + w * .76, y1)], fill=(150, 130, 110))
        draw.polygon([(x0 + w * .82, y1), (x0 + w * .82, y0 + h * .40), (x0 + w * .96, y0 + h * .40), (x0 + w * .96, y1)], fill=(120, 104, 88))
        for fy in range(3):
            for fx in range(2):
                draw.rectangle([x0 + w * (.34 + fx * .08), y0 + h * (.32 + fy * .18), x0 + w * (.38 + fx * .08), y0 + h * (.38 + fy * .18)], fill=(232, 196, 90))
        draw.ellipse([x0 + w * .33, y0 + h * .05, x0 + w * .55, y0 + h * .30], fill=(255, 200, 60))
        draw.ellipse([x0 + w * .38, y0 + h * .10, x0 + w * .50, y0 + h * .25], fill=(255, 240, 160))
        draw.ellipse([x0 + w * .60, y0 + h * .30, x0 + w * .74, y0 + h * .46], fill=(180, 180, 180))
    elif kind == "ocean":  # MH370 search vessel + sonar
        draw.rectangle([x0, y0, x1, y1], fill=(SKY))
        draw.rectangle([x0, y0 + h * .58, x1, y1], fill=(28, 74, 110))
        draw.rectangle([x0 + w * .14, y0 + h * .38, x0 + w * .86, y0 + h * .58], fill=(240, 240, 240))
        draw.rectangle([x0 + w * .40, y0 + h * .22, x0 + w * .58, y0 + h * .38], fill=(200, 60, 50))
        draw.line([x0 + w * .48, y0 + h * .08, x0 + w * .48, y0 + h * .22], fill=(60, 60, 60), width=2)
        draw.ellipse([x0 + w * .42, y0 + h * .62, x0 + w * .58, y0 + h * .80], fill=(255, 220, 90))
        draw.arc([x0 + w * .36, y0 + h * .55, x0 + w * .64, y0 + h * .88], 0, 180, fill=(255, 220, 90), width=2)
        draw.arc([x0 + w * .30, y0 + h * .48, x0 + w * .70, y0 + h * .95], 0, 180, fill=(255, 220, 90), width=2)
        for wx in range(4):
            draw.arc([x0 + w * (.05 + wx * .22), y0 + h * .78, x0 + w * (.18 + wx * .22), y0 + h * .95], 200, 340, fill=(180, 210, 230), width=2)
    elif kind == "jet":  # F-16 + drone boat
        draw.rectangle([x0, y0, x1, y1], fill=(SKY))
        draw.rectangle([x0, y0 + h * .70, x1, y1], fill=(32, 84, 120))
        draw.polygon([(x0 + w * .12, y0 + h * .30), (x0 + w * .30, y0 + h * .18), (x0 + w * .62, y0 + h * .30), (x0 + w * .30, y0 + h * .44)], fill=(120, 130, 140))
        draw.polygon([(x0 + w * .30, y0 + h * .18), (x0 + w * .52, y0 + h * .10), (x0 + w * .52, y0 + h * .30)], fill=(100, 110, 120))
        draw.polygon([(x0 + w * .28, y0 + h * .44), (x0 + w * .40, y0 + h * .58), (x0 + w * .30, y0 + h * .58)], fill=(100, 110, 120))
        draw.rectangle([x0 + w * .58, y0 + h * .78, x0 + w * .88, y0 + h * .88], fill=(240, 240, 240))
        draw.rectangle([x0 + w * .68, y0 + h * .70, x0 + w * .78, y0 + h * .78], fill=(200, 60, 50))
        draw.line([x0 + w * .20, y0 + h * .34, x0 + w * .10, y0 + h * .60], fill=(255, 255, 255), width=2)
    elif kind == "flood":  # Azores street flood, cars piled
        draw.rectangle([x0, y0, x1, y1], fill=(120, 140, 150))
        draw.rectangle([x0, y0 + h * .55, x1, y1], fill=(110, 90, 60))
        draw.polygon([(x0, y0 + h * .55), (x1, y0 + h * .62), (x1, y1), (x0, y1)], fill=(90, 70, 110))
        draw.rectangle([x0 + w * .08, y0 + h * .60, x0 + w * .34, y0 + h * .78], fill=(176, 30, 36))
        draw.rectangle([x0 + w * .12, y0 + h * .64, x0 + w * .30, y0 + h * .70], fill=(180, 210, 230))
        draw.rectangle([x0 + w * .40, y0 + h * .55, x0 + w * .66, y0 + h * .73], fill=(40, 90, 160))
        draw.rectangle([x0 + w * .44, y0 + h * .59, x0 + w * .62, y0 + h * .65], fill=(180, 210, 230))
        draw.rectangle([x0 + w * .68, y0 + h * .68, x0 + w * .90, y0 + h * .84], fill=(220, 220, 220))
        draw.rectangle([x0 + w * .72, y0 + h * .72, x0 + w * .86, y0 + h * .78], fill=(180, 210, 230))
        draw.ellipse([x0 + w * .30, y0 + h * .08, x0 + w * .45, y0 + h * .22], fill=(200, 200, 200))
        draw.ellipse([x0 + w * .55, y0 + h * .14, x0 + w * .72, y0 + h * .28], fill=(170, 170, 170))
    elif kind == "f1":  # Abu Dhabi GP, race car + flag
        draw.rectangle([x0, y0, x1, y1], fill=(30, 30, 60))
        draw.ellipse([x0 + w * .68, y0 + h * .10, x0 + w * .92, y0 + h * .38], fill=(245, 222, 160))
        draw.rectangle([x0, y0 + h * .62, x1, y1], fill=(60, 60, 60))
        draw.rectangle([x0, y0 + h * .62, x1, y0 + h * .68], fill=(255, 255, 255))
        draw.polygon([(x0 + w * .10, y0 + h * .55), (x0 + w * .30, y0 + h * .45), (x0 + w * .68, y0 + h * .48), (x0 + w * .86, y0 + h * .58), (x0 + w * .86, y0 + h * .66), (x0 + w * .10, y0 + h * .66)], fill=(200, 30, 40))
        draw.ellipse([x0 + w * .22, y0 + h * .60, x0 + w * .34, y0 + h * .74], fill=(20, 20, 20))
        draw.ellipse([x0 + w * .68, y0 + h * .60, x0 + w * .80, y0 + h * .74], fill=(20, 20, 20))
        draw.rectangle([x0 + w * .36, y0 + h * .50, x0 + w * .52, y0 + h * .58], fill=(20, 20, 20))
        for i in range(4):
            draw.rectangle([x0 + w * (.02 + (i % 2) * .05), y0 + h * (.05 + (i // 2) * .08), x0 + w * (.07 + (i % 2) * .05), y0 + h * (.13 + (i // 2) * .08)], fill=(255, 255, 255) if i % 2 == 0 else (20, 20, 20))
    elif kind == "ebola":  # hazmat truck, Congo
        draw.rectangle([x0, y0, x1, y1], fill=(200, 220, 190))
        draw.rectangle([x0, y0 + h * .68, x1, y1], fill=(150, 110, 70))
        draw.rectangle([x0 + w * .12, y0 + h * .45, x0 + w * .60, y0 + h * .72], fill=(240, 240, 240))
        draw.rectangle([x0 + w * .60, y0 + h * .52, x0 + w * .80, y0 + h * .72], fill=(200, 60, 50))
        draw.rectangle([x0 + w * .64, y0 + h * .56, x0 + w * .76, y0 + h * .64], fill=(180, 210, 230))
        draw.ellipse([x0 + w * .20, y0 + h * .68, x0 + w * .28, y0 + h * .78], fill=(20, 20, 20))
        draw.ellipse([x0 + w * .66, y0 + h * .68, x0 + w * .74, y0 + h * .78], fill=(20, 20, 20))
        draw.ellipse([x0 + w * .30, y0 + h * .18, x0 + w * .42, y0 + h * .34], fill=(255, 255, 255))
        draw.rectangle([x0 + w * .34, y0 + h * .32, x0 + w * .38, y0 + h * .44], fill=(255, 255, 255))
        draw.rectangle([x0 + w * .33, y0 + h * .50, x0 + w * .34, y0 + h * .52], fill=(176, 30, 36))
        draw.rectangle([x0 + w * .37, y0 + h * .50, x0 + w * .38, y0 + h * .52], fill=(176, 30, 36))
    elif kind == "parliament":  # India parliament
        draw.rectangle([x0, y0, x1, y1], fill=(SKY))
        draw.rectangle([x0, y0 + h * .72, x1, y1], fill=(120, 140, 90))
        draw.polygon([(cx - w * .28, y0 + h * .72), (cx - w * .28, y0 + h * .42), (cx, y0 + h * .22), (cx + w * .28, y0 + h * .42), (cx + w * .28, y0 + h * .72)], fill=(200, 170, 120))
        draw.rectangle([cx - w * .30, y0 + h * .70, cx + w * .30, y0 + h * .76], fill=(170, 140, 95))
        for px in range(4):
            draw.rectangle([cx - w * (.24 - px * .13), y0 + h * .48, cx - w * (.19 - px * .13), y0 + h * .70], fill=(240, 230, 210))
        draw.rectangle([cx - w * .06, y0 + h * .58, cx + w * .06, y0 + h * .72], fill=(60, 50, 40))
    elif kind == "hooch":  # hospital ward, Odisha
        draw.rectangle([x0, y0, x1, y1], fill=(220, 230, 225))
        draw.rectangle([x0 + w * .10, y0 + h * .55, x0 + w * .90, y0 + h * .85], fill=(255, 255, 255))
        draw.rectangle([x0 + w * .12, y0 + h * .48, x0 + w * .34, y0 + h * .58], fill=(255, 255, 255))
        draw.ellipse([x0 + w * .18, y0 + h * .42, x0 + w * .28, y0 + h * .54], fill=(220, 180, 140))
        draw.rectangle([x0 + w * .55, y0 + h * .30, x0 + w * .62, y0 + h * .55], fill=(180, 200, 210))
        draw.rectangle([x0 + w * .70, y0 + h * .35, x0 + w * .82, y0 + h * .55], fill=(255, 255, 255))
        draw.rectangle([x0 + w * .74, y0 + h * .40, x0 + w * .76, y0 + h * .50], fill=(176, 30, 36))
        draw.rectangle([x0 + w * .72, y0 + h * .44, x0 + w * .80, y0 + h * .46], fill=(176, 30, 36))
    elif kind == "cricket":  # WBBL bat + ball
        draw.rectangle([x0, y0, x1, y1], fill=(90, 160, 80))
        draw.ellipse([x0 + w * .55, y0 + h * .62, x1, y1], fill=(200, 170, 110))
        draw.rectangle([x0 + w * .30, y0 + h * .18, x0 + w * .44, y0 + h * .55], fill=(220, 190, 140))
        draw.rectangle([x0 + w * .33, y0 + h * .55, x0 + w * .41, y0 + h * .78], fill=(120, 90, 60))
        draw.ellipse([x0 + w * .62, y0 + h * .30, x0 + w * .78, y0 + h * .48], fill=(176, 30, 36))
        draw.arc([x0 + w * .62, y0 + h * .30, x0 + w * .78, y0 + h * .48], 300, 60, fill=(255, 255, 255), width=2)
        draw.ellipse([x0 + w * .10, y0 + h * .70, x0 + w * .22, y0 + h * .84], fill=(255, 255, 255))
    elif kind == "coastguard":  # Senkaku patrol ships
        draw.rectangle([x0, y0, x1, y1], fill=(SKY))
        draw.rectangle([x0, y0 + h * .60, x1, y1], fill=(32, 84, 120))
        draw.rectangle([x0 + w * .08, y0 + h * .42, x0 + w * .52, y0 + h * .60], fill=(240, 240, 240))
        draw.rectangle([x0 + w * .20, y0 + h * .30, x0 + w * .36, y0 + h * .42], fill=(200, 60, 50))
        draw.rectangle([x0 + w * .62, y0 + h * .50, x0 + w * .92, y0 + h * .64], fill=(60, 90, 120))
        draw.rectangle([x0 + w * .70, y0 + h * .40, x0 + w * .82, y0 + h * .50], fill=(40, 70, 100))
        draw.polygon([(x0 + w * .55, y0 + h * .50), (x0 + w * .60, y0 + h * .38), (x0 + w * .65, y0 + h * .50)], fill=(120, 140, 120))
    elif kind == "missile":  # Houthi missile over port
        draw.rectangle([x0, y0, x1, y1], fill=(40, 50, 80))
        draw.ellipse([x0 + w * .70, y0 + h * .08, x0 + w * .86, y0 + h * .26], fill=(245, 222, 160))
        draw.rectangle([x0, y0 + h * .68, x1, y1], fill=(50, 60, 70))
        draw.polygon([(x0 + w * .10, y1), (x0 + w * .10, y0 + h * .55), (x0 + w * .22, y0 + h * .55), (x0 + w * .22, y1)], fill=(90, 90, 100))
        draw.polygon([(x0 + w * .30, y1), (x0 + w * .30, y0 + h * .62), (x0 + w * .44, y0 + h * .62), (x0 + w * .44, y1)], fill=(110, 110, 120))
        draw.polygon([(x0 + w * .52, y1), (x0 + w * .52, y0 + h * .50), (x0 + w * .66, y0 + h * .50), (x0 + w * .66, y1)], fill=(90, 90, 100))
        draw.line([x0 + w * .78, y0 + h * .10, x0 + w * .55, y0 + h * .45], fill=(255, 160, 60), width=3)
        draw.ellipse([x0 + w * .50, y0 + h * .40, x0 + w * .60, y0 + h * .52], fill=(255, 200, 80))
    elif kind == "tariff":  # tariff bars + factory
        draw.rectangle([x0, y0, x1, y1], fill=(240, 235, 220))
        for i, bh in enumerate([0.25, 0.45, 0.65]):
            draw.rectangle([x0 + w * (.12 + i * .20), y0 + h * (.85 - bh), x0 + w * (.26 + i * .20), y0 + h * .85], fill=[(120, 140, 160), (176, 30, 36), (140, 30, 30)][i])
        draw.polygon([(x0 + w * .70, y0 + h * .85), (x0 + w * .70, y0 + h * .55), (x0 + w * .78, y0 + h * .55), (x0 + w * .78, y0 + h * .42), (x0 + w * .86, y0 + h * .42), (x0 + w * .86, y0 + h * .55), (x0 + w * .94, y0 + h * .55), (x0 + w * .94, y0 + h * .85)], fill=(90, 90, 100))


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 92], fill=NAVY)
d.rectangle([0, 90, W, 92], fill=GOLD)
d.text((16, 10), "THE WORLD IN ONE DAY", font=SANS_B(15), fill=GOLD_L)
d.text((16, 28), "Sunday 6 December 2026", font=SERIF_B(42), fill=(255, 255, 255))
d.text((W - 16 - d.textlength("32 STORIES  ·  12 REGIONS  ·  18 SCENES", font=SANS_B(12)), 14),
       "32 STORIES  ·  12 REGIONS  ·  18 SCENES", font=SANS_B(12), fill=GOLD_L)
d.text((W - 16 - d.textlength("SUNDAY EDITION — BUILT 11:30 UTC", font=SANS(11)), 36),
       "SUNDAY EDITION — BUILT 11:30 UTC", font=SANS(11), fill=(200, 210, 230))

# subhead
d.rectangle([0, 92, W, 118], fill=RED)
d.text((16, 99), "REKO DIQ SIEGE ENDS  ·  BARROW LEADS GAMBIA COUNT  ·  KYIV HIT BY 123 DRONES  ·  HAMAS CHIEF KILLED  ·  MH370 SEARCH RESUMES",
       font=SANS_B(12), fill=(255, 255, 255))

# numbers strip
NUMBERS = [("26", "KILLED IN FUJIAN\nTUNNEL FIRE"),
           ("12+", "KILLED IN OVERNIGHT\nUKRAINE BARRAGE"),
           ("8", "HOSTAGES KILLED\nAT REKO DIQ MINE"),
           ("164,694", "VOTES FOR BARROW\n64% OF GAMBIA IN"),
           ("239", "SOULS ABOARD\nMH370, SEARCH ON"),
           ("6,025", "EBOLA DEAD IN\nCONGO OUTBREAK")]
cw = W // 6
for i, (n, lab) in enumerate(NUMBERS):
    x = i * cw
    if i:
        d.line([x, 124, x, 146], fill=LINE, width=1)
    tw = d.textlength(n, font=SERIF_B(24))
    d.text((x + (cw - tw) / 2, 120), n, font=SERIF_B(24), fill=NAVY)
    for j, ln in enumerate(lab.split("\n")):
        lw = d.textlength(ln, font=SANS_B(8))
        d.text((x + (cw - lw) / 2, 148 + j * 10), ln, font=SANS_B(8), fill=MUTE)
d.line([0, 170, W, 170], fill=LINE, width=1)

# ---------------------------------------------------------------- heroes
HEROES = [
    dict(kind="mine", no="1", head="Siege ends at Reko Diq — 8 hostages dead, mine shut",
         body="Militants stormed Barrick's copper-gold camp on Friday; troops killed all 7 attackers and freed 1,300 staff.",
         why="WHY IT MATTERS: A top copper deposit is shut — a blow to Pakistan's bid for foreign mining cash.",
         src="AP · CNN · Barrick", badge="CONFIRMED"),
    dict(kind="ballot", no="2", head="Barrow nears a third term as Gambia counts the marbles",
         body="Barrow leads 164,694 votes (49.9%) to Darboe's 92,204 (27.9%); 64.15% in at 10:00 GMT, declaration due tonight.",
         why="WHY IT MATTERS: Gambians vote with marbles in drums, and the count decides a one-round race with no run-off.",
         src="IEC · Alkamba Times", badge="REPORTED"),
    dict(kind="kyiv", no="3", head="Kyiv hit by 123 drones and 25 missiles overnight",
         body="At least 12 killed across Ukraine; ballistic missiles hit Kyiv and Kaniv dam. Zelenskyy: 'We need more Patriots.'",
         why="WHY IT MATTERS: Cruise missiles were all downed — but ballistic ones got through, and Ukraine lacks interceptors.",
         src="Zelenskyy · officials", badge="REPORTED"),
]
hy, hh = 176, 240
hw = (W - 16 - 20) // 3
for i, hro in enumerate(HEROES):
    x = 8 + i * (hw + 10)
    d.rectangle([x, hy, x + hw, hy + hh], outline=LINE, width=1, fill=(255, 255, 255))
    scene(d, hro["kind"], x + 1, hy + 1, x + hw - 1, hy + 121)
    chip(d, x + hw - 34, hy + 6, hro["no"], RED, font=SANS_B(12))
    y = hy + 126
    y = text_block(d, x + 8, y, hro["head"], SERIF_B(15), hw - 16, INK, leading=18, max_lines=2)
    y = text_block(d, x + 8, y + 2, hro["body"], SANS(10), hw - 16, (60, 58, 52), leading=12, max_lines=2)
    y = text_block(d, x + 8, y + 3, hro["why"], SANS(9), hw - 16, RED, leading=11, max_lines=2)
    badge(d, x + 8, hy + hh - 22, hro["badge"])
    sw = d.textlength(hro["src"], font=SANS(9))
    d.text((x + hw - 8 - sw, hy + hh - 20), hro["src"], font=SANS(9), fill=MUTE)

# ---------------------------------------------------------------- pictured
d.text((8, 422), "PICTURED — 15 MORE STORIES FROM SUNDAY", font=SANS_B(12), fill=NAVY)
d.line([8, 440, W - 8, 440], fill=NAVY, width=1)

PICS = [
    ("tanker", "4", "Hormuz: tankers hit by mines — claim", "IRGC claims 5 tankers hit mines; Indian tanker Desh Viraat hit off Fujairah, crew safe.", "CLAIM", "IRGC · ToI"),
    ("fort", "5", "Fort Hood gunman executed by firing squad", "Hasan, who killed 13 in 2009, executed — first US military execution since 1961.", "CONFIRMED", "AP"),
    ("tunnel", "6", "26 killed in Fujian tunnel fire", "Truck tyre fire filled the Jikeng Tunnel with smoke, trapping a bus; driver detained.", "CONFIRMED", "CCTV · Xinhua"),
    ("gaza", "7", "Israel says Hamas military chief killed", "Fifth wing chief since Oct 2023, killed in an overnight Gaza City strike; 4 dead.", "REPORTED", "Reuters · IDF"),
    ("ocean", "8", "MH370 search resumes after 12 years", "Ocean Infinity restarts the seabed hunt for the jet that vanished with 239 aboard.", "CONFIRMED", "Reuters"),
    ("jet", "9", "US probes F-16 downing as friendly fire", "Jet fell near Hormuz on Friday; a drone boat pulled the pilot from the sea.", "REPORTED", "CNN · WSJ"),
    ("flood", "10", "Azores floods sweep cars through streets", "Flash floods on São Miguel injure 13, leave 23 homeless and wreck hundreds of cars.", "CONFIRMED", "Al Jazeera"),
    ("f1", "11", "F1 finale today: Hadjar on maiden pole", "Abu Dhabi GP at 13:00 UTC; Antonelli already champion, Hadjar hunts a first win.", "TODAY", "F1"),
    ("ebola", "12", "Two Ebola drivers killed in Congo attack", "Supply workers shot in Bafwasende as the outbreak toll reaches 6,025 dead.", "CONFIRMED", "WHO · Reuters"),
    ("parliament", "13", "India: Lok Sabha set to grow to 850 seats", "Bill passed by Parliament; 14 states must ratify it before it reaches the President.", "CONFIRMED", "AP · ToI"),
    ("hooch", "14", "Odisha hooch tragedy toll rises to 37", "Ninety-six still in hospital in Balasore; a judicial inquiry is ordered.", "CONFIRMED", "ToI"),
    ("cricket", "15", "Sixers win WBBL by one wicket, one ball", "Gardner takes 3-15 and scores 40 as Sydney chase 124 — a third title in nine years.", "CONFIRMED", "Cricinfo"),
    ("coastguard", "16", "China drives off Japanese boat at Senkaku", "Chinese vessels enter the disputed waters for a second day — the 22nd case in 2026.", "CONFIRMED", "Reuters"),
    ("missile", "17", "Houthis fire missile at Saudi port", "Strike claimed on Farasan; Riyadh says it downed two drones and the coalition hit Sanaa.", "REPORTED", "Arab News"),
    ("tariff", "18", "Trump renews 300% tariff threat", "Firms with no US factory face 100–300%, he told the Reagan Forum.", "REPORTED", "Reagan Forum"),
]
py, ph = 444, 104
pw = (W - 16 - 4 * 6) // 5
for i, (kind, no, head, body, bd, src) in enumerate(PICS):
    r, c = divmod(i, 5)
    x = 8 + c * (pw + 6)
    y = py + r * (ph + 4)
    d.rectangle([x, y, x + pw, y + ph], outline=LINE, width=1, fill=(255, 255, 255))
    scene(d, kind, x + 1, y + 1, x + pw - 1, y + 44)
    chip(d, x + pw - 26, y + 4, no, NAVY, font=SANS_B(10))
    ty = y + 47
    ty = text_block(d, x + 5, ty, head, SANS_B(10), pw - 10, INK, leading=11, max_lines=2)
    ty = text_block(d, x + 5, ty + 1, body, SANS(8), pw - 10, (60, 58, 52), leading=9, max_lines=2)
    badge(d, x + 5, y + ph - 15, bd)
    sw = d.textlength(src, font=SANS(8))
    d.text((x + pw - 5 - sw, y + ph - 13), src, font=SANS(8), fill=MUTE)

# ---------------------------------------------------------------- map + ALSO
my = 444 + 3 * 104 + 2 * 4 + 8  # 772
d.text((8, my), "THE WORLD AT A GLANCE", font=SANS_B(12), fill=NAVY)
d.text((330, my), "ALSO ON SUNDAY — 14 MORE", font=SANS_B(12), fill=NAVY)
d.line([8, my + 16, W - 8, my + 16], fill=NAVY, width=1)
my += 20
map_h = 104
d.rectangle([8, my, 318, my + map_h], fill=NAVY2)
# abstract continents
d.polygon([(28, my + 30), (60, my + 22), (86, my + 34), (78, my + 62), (52, my + 78), (30, my + 58)], fill=(70, 120, 90))
d.polygon([(96, my + 40), (120, my + 30), (140, my + 44), (132, my + 66), (108, my + 70)], fill=(70, 120, 90))
d.polygon([(150, my + 22), (200, my + 16), (230, my + 30), (215, my + 52), (180, my + 58), (158, my + 44)], fill=(70, 120, 90))
d.polygon([(205, my + 55), (260, my + 48), (300, my + 62), (285, my + 92), (235, my + 96), (212, my + 78)], fill=(70, 120, 90))
d.polygon([(262, my + 88), (292, my + 86), (300, my + 98), (272, my + 102)], fill=(70, 120, 90))
pins = [(70, my + 48, "GAMBIA", 1), (118, my + 52, "CONGO", 1), (168, my + 34, "KYIV", 1),
        (212, my + 56, "HORMUZ", 1), (235, my + 72, "REKO DIQ", 1), (292, my + 88, "FUJIAN", -1),
        (296, my + 100, "SYDNEY", -1), (40, my + 34, "FORT HOOD", 1), (140, my + 26, "AZORES", 1)]
for px, py2, lab, side in pins:
    d.ellipse([px - 4, py2 - 4, px + 4, py2 + 4], fill=GOLD, outline=(255, 255, 255), width=1)
    lw = d.textlength(lab, font=SANS_B(7))
    lx = px + 6 if side > 0 else px - 6 - lw
    d.text((lx, py2 - 5), lab, font=SANS_B(7), fill=(255, 255, 255))
d.text((14, my + map_h - 14), "PINS: THE DAY'S HOT SPOTS", font=SANS_B(8), fill=(200, 210, 230))

ALSO = [
    ("19", "RBI: Sensex +430 to 83,797 after a 50bp hike to 6.00%", "ToI"),
    ("20", "Ladakh polls: Congress wins 33 hill-council seats, BJP 10", "ToI"),
    ("21", "Eisenkot deadline: form a government or elections", "Arab News"),
    ("22", "Syria waits for new Israeli government for a deal", "Arab News"),
    ("23", "Hezbollah protests block Beirut roads for a fifth day", "Arab News"),
    ("24", "Doha: Saudi, Egypt, Pakistan, Turkey ministers meet", "Arab News"),
    ("25", "Ambedkar tributes: Modi visits Madurai temple today", "ToI"),
    ("26", "India name Sri Lanka squads; Gill captains ODIs", "ToI"),
    ("27", "F2: Dunne champion as title rival Tsolov crashes", "F1"),
    ("28", "F1 extends its Abu Dhabi finale deal until 2040", "F1"),
    ("29", "Fed decision due Wednesday 9 Dec", "Reuters"),
    ("30", "La Niña signals by mid-2027 may favour monsoon", "ToI"),
    ("31", "Ukraine gets first Gripen jets at start of 2027", "Euronews"),
    ("32", "Vande Bharat sleeper trains run at 112% occupancy", "ToI"),
]
ax = 330
for i, (no, txt, src) in enumerate(ALSO):
    col, row = divmod(i, 7)
    x = ax + col * 345
    y = my + row * 16
    d.text((x, y), no + ".", font=SANS_B(10), fill=RED)
    d.text((x + 22, y), txt, font=SANS(10), fill=INK)
    tw = d.textlength(txt, font=SANS(10))
    d.text((x + 22 + tw + 6, y + 1), src, font=SANS(8), fill=MUTE)

# ---------------------------------------------------------------- region bar
ry = my + map_h + 8
d.text((8, ry), "REGIONS:", font=SANS_B(10), fill=NAVY)
REGIONS = ["W. Africa 1", "C. Africa 1", "Middle East 8", "Gulf 2", "S. Asia 9",
           "E. Asia 2", "SE Asia 1", "Europe 2", "N. America 3", "Oceania 1",
           "Atlantic 1", "Global 1"]
rx = 78
for rg in REGIONS:
    wch = chip(d, rx, ry - 2, rg, NAVY2, font=SANS_B(9))
    rx += wch + 5

# ---------------------------------------------------------------- timeline
ty = ry + 22
d.rectangle([0, ty, W, ty + 30], fill=NAVY)
TL = [("03:00", "Gambia 19% in"), ("08:04", "IDF: Hamas chief killed"),
      ("10:00", "Gambia 64% in"), ("11:30", "This page built"),
      ("13:00", "F1 finale DUE"), ("19:17 Sat", "Hasan executed"),
      ("15:50 Fri", "Fujian fire"), ("Wed 9 Dec", "Fed decision DUE")]
tx = 10
for t, lab in TL:
    d.text((tx, ty + 4), t, font=SANS_B(10), fill=GOLD_L)
    d.text((tx, ty + 16), lab, font=SANS(9), fill=(255, 255, 255))
    tx += max(d.textlength(t, font=SANS_B(10)), d.textlength(lab, font=SANS(9))) + 16
d.text((10, ty + 30), "", font=SANS(9), fill=(255, 255, 255))

# ---------------------------------------------------------------- footer: date check + how sure
fy = ty + 34
d.rectangle([0, fy, W, fy + 26], fill=PAPER)
dc1 = "DATE CHECK — Built 11:30 UTC 6 Dec 2026 from reporting published on 6 Dec. F1 race + Gambia declaration are TODAY's agenda, outcomes pending."
dc2 = "Fujian fire (Fri), Fort Hood (Sat), Reko Diq siege (Fri–Sat), WBBL final (Sat) and the RBI move (Fri) are in because they reached the 6 Dec morning papers."
d.text((8, fy), dc1, font=SANS(9), fill=(60, 58, 52))
d.text((8, fy + 12), dc2, font=SANS(9), fill=(60, 58, 52))
fy += 28
d.line([8, fy, W - 8, fy], fill=LINE, width=1)
fy += 5
d.text((8, fy), "LEFT OUT, NOT 6 DEC: Kyiv embassy damage (3 Dec) · Türkiye quake M5.5 (3 Dec) · UAE quits Sudan Quad (2 Dec) · Epstein vote (2 Dec). Sri Lanka 355 NOT used (DMC 1 Dec 2025).",
       font=SANS_B(9), fill=RED)
fy += 14
d.text((8, fy), "HOW SURE: OFFICIAL = government statement · CONFIRMED = two independent reports · REPORTED = one trusted report · CLAIM = one side alleges · TODAY = scheduled, outcome pending",
       font=SANS(9), fill=(60, 58, 52))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
