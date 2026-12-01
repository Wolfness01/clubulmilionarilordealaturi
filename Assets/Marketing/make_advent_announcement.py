# Roblox community announcement picture: "Advent Calendar OUT NOW!" (2026-12-01)
# Roblox shows announcement images at 930 x 480. Drawn at 3x, then scaled down.
# No hidden calendar rewards are shown (only the 30 days of VIP, which is public in the game).
# Run: python Assets/Marketing/make_advent_announcement.py
import glob
import math
import os
import random

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "Renders", "Marketing")
os.makedirs(OUT, exist_ok=True)
S = 3
W, H = 930 * S, 480 * S
random.seed(24)

# Fredoka (the game's font) comes with Roblox Studio
fonts = sorted(glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Roblox\Versions\*\content\fonts\FredokaOne-Regular.ttf")))
FONT = fonts[-1] if fonts else r"C:\Windows\Fonts\seguibl.ttf"


def font(size):
    return ImageFont.truetype(FONT, size)


def art(*parts):
    return Image.open(os.path.join(ROOT, *parts)).convert("RGBA")


def vgrad(w, h, *cols):
    """vertical gradient through any number of colours"""
    g = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(1, h - 1) * (len(cols) - 1)
        i = min(int(t), len(cols) - 2)
        f = t - i
        g.putpixel((0, y), tuple(int(a + (b - a) * f) for a, b in zip(cols[i], cols[i + 1])))
    return g.resize((w, h)).convert("RGBA")


def rrect_mask(w, h, r):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=255)
    return m


def glow(img, cx, cy, r, col, strength=1.0):
    """soft round light"""
    g = Image.radial_gradient("L").resize((r * 2, r * 2), Image.BICUBIC)
    g = g.point(lambda v: int(max(0, 1 - v / 181) ** 1.8 * 255 * strength))
    layer = Image.new("RGBA", (r * 2, r * 2), col + (0,))
    layer.putalpha(g)
    full = Image.new("RGBA", img.size, (0, 0, 0, 0))
    full.paste(layer, (cx - r, cy - r))
    img.alpha_composite(full)


def rays(img, cx, cy, r, n, col, alpha, turn=0.0):
    layer = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(layer)
    for k in range(n):
        a = turn + k * 2 * math.pi / n
        w = math.pi / n * 0.5
        d.polygon([(cx, cy), (cx + r * math.cos(a - w), cy + r * math.sin(a - w)),
                   (cx + r * math.cos(a + w), cy + r * math.sin(a + w))], fill=alpha)
    layer = layer.filter(ImageFilter.GaussianBlur(5))
    fade = Image.radial_gradient("L").resize((r * 2, r * 2)).point(lambda v: int(max(0, 1 - v / 181) * 255))
    f = Image.new("L", img.size, 0)
    f.paste(fade, (cx - r, cy - r))
    c = Image.new("RGBA", img.size, col + (0,))
    c.putalpha(ImageChops.multiply(layer, f))
    img.alpha_composite(c)


def paste_c(img, im, cx, cy, shadow=0):
    x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    full = Image.new("RGBA", img.size, (0, 0, 0, 0))
    full.paste(im, (x, y))
    if shadow:
        a = full.getchannel("A")
        sh = Image.new("RGBA", img.size, (8, 2, 40, 0))
        sh.putalpha(ImageChops.offset(a, 0, shadow).filter(ImageFilter.GaussianBlur(shadow)).point(lambda v: int(v * .6)))
        img.alpha_composite(sh)
    img.alpha_composite(full)


def text_img(text, size, cols, stroke, edge=(22, 8, 46), depth=12, inner=None):
    """chunky sticker text on its own transparent image: gradient, gloss, dark edge, 3D depth"""
    f = font(size)
    b = f.getbbox(text, stroke_width=stroke)
    pad = 20
    w, h = b[2] - b[0] + pad * 2, b[3] - b[1] + pad * 2 + depth
    ox, oy = pad - b[0], pad - b[1]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for k in range(depth, -1, -2):
        d.text((ox, oy + k), text, font=f, fill=edge, stroke_width=stroke, stroke_fill=edge)
    if inner:  # thin coloured rim between the letters and the dark edge
        d.text((ox, oy), text, font=f, fill=inner, stroke_width=max(4, stroke // 3), stroke_fill=inner)
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).text((ox, oy), text, font=f, fill=255)
    y0, y1 = m.getbbox()[1], m.getbbox()[3]
    fill = Image.new("RGBA", (w, h))
    fill.paste(vgrad(w, y1 - y0, *cols), (0, y0))
    im.paste(fill, (0, 0), m)
    up = Image.new("L", (w, h), 0)
    ImageDraw.Draw(up).rectangle([0, y0, w, y0 + int((y1 - y0) * .42)], fill=75)
    im.paste(Image.new("RGBA", (w, h), (255, 255, 255, 255)), (0, 0), ImageChops.multiply(up, m))
    return im


def fit_text(text, width, cols, stroke, **kw):
    size = 600
    while font(size).getlength(text) + stroke * 2 > width:
        size -= 6
    return text_img(text, size, cols, stroke, **kw)


def snow_bank(img, base, amp, cols, seed):
    """fluffy snow hill along the bottom"""
    r = random.Random(seed)
    m = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(m)
    x = -80
    while x < W + 80:
        rad = r.randint(90, 170)
        y = base + amp * math.sin(x / 420 + seed)
        d.ellipse([x - rad * 1.5, y, x + rad * 1.5, y + rad * 2], fill=255)
        x += int(rad * 0.9)
    d.rectangle([0, min(H - 1, int(base + amp + 110)), W, H], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(3))
    body = Image.new("RGBA", img.size)
    top = int(base - amp)
    body.paste(vgrad(W, H - top, *cols), (0, top))
    img.paste(body, (0, 0), m)


# ---------------------------------------------------------------- background
img = vgrad(W, H, (38, 14, 120), (98, 34, 205), (182, 84, 240))
CAL_X, CAL_Y = 2110, 722          # calendar centre
rays(img, CAL_X, CAL_Y, 2500, 26, (255, 150, 255), 120, 0.05)
glow(img, CAL_X, CAL_Y, 1250, (255, 130, 240), .75)
for _ in range(150):
    x, y, r = random.randint(0, W), random.randint(0, H), random.choice([3, 4, 5, 6, 8, 11])
    ImageDraw.Draw(img).ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 255))
snow_bank(img, 1245, 34, [(214, 226, 255), (150, 170, 250)], 2)

# ---------------------------------------------------------------- calendar
CW, CH = 1130, 1120
M = 150                            # room around the board (snow, lights)
cal = Image.new("RGBA", (CW + M * 2, CH + M * 2), (0, 0, 0, 0))


def plate(target, x, y, w, h, r, *cols):
    target.paste(vgrad(w, h, *cols), (x, y), rrect_mask(w, h, r))


plate(cal, M - 12, M + 4, CW + 24, CH + 30, 74, (60, 4, 24), (40, 2, 18))          # dark edge / depth
plate(cal, M, M, CW, CH, 64, (255, 232, 120), (255, 170, 30), (214, 110, 10))      # gold frame
plate(cal, M + 16, M + 16, CW - 32, CH - 32, 52, (226, 34, 60), (140, 8, 40))      # red frame
IN = 64
plate(cal, M + IN, M + IN, CW - IN * 2, CH - IN * 2, 34, (46, 16, 92), (26, 8, 62))  # inside

JEWEL = [((255, 92, 112), (206, 18, 56)), ((66, 222, 130), (8, 138, 74)),
         ((76, 186, 255), (18, 96, 220)), ((200, 124, 255), (120, 44, 214))]
GAP = 18
gx, gy = M + IN + GAP, M + IN + GAP
cw = (CW - IN * 2 - GAP * 6) // 5
ch = (CH - IN * 2 - GAP * 6) // 5
for day in range(1, 25):
    i = day - 1
    cx, cy = gx + (i % 5) * (cw + GAP), gy + (i // 5) * (ch + GAP)
    w = cw * 2 + GAP if day == 24 else cw
    if day == 1:  # open: bright golden hole, its door is swung to the left
        plate(cal, cx - 6, cy - 6, w + 12, ch + 12, 26, (255, 240, 150), (255, 186, 40))
        plate(cal, cx + 6, cy + 6, w - 12, ch - 12, 20, (255, 255, 235), (255, 226, 110))
        continue
    top, bot = ((255, 236, 110), (255, 156, 16)) if day == 24 else JEWEL[(i % 5 + (i // 5) * 2) % 4]
    plate(cal, cx, cy + 9, w, ch, 24, (14, 2, 40), (14, 2, 40))
    plate(cal, cx, cy, w, ch, 24, top, bot)
    gloss = Image.new("RGBA", (w - 20, int(ch * .34)), (255, 255, 255, 64))
    cal.paste(Image.alpha_composite(cal.crop((cx + 10, cy + 10, cx + w - 10, cy + 10 + gloss.height)), gloss),
              (cx + 10, cy + 10), rrect_mask(gloss.width, gloss.height, 16))
    num = text_img(str(day), 138 if day == 24 else 106, [(255, 255, 255), (255, 244, 214)], 11,
                   edge=(110, 48, 0) if day == 24 else (28, 6, 58), depth=6)
    paste_c(cal, num, cx + w / 2, cy + ch / 2 + 2)

# snow on top of the board
m = Image.new("L", cal.size, 0)
md = ImageDraw.Draw(m)
x = M - 20
while x < M + CW + 10:
    r = random.randint(34, 62)
    md.ellipse([x - r, M - r * .95, x + r, M + r * random.uniform(.5, .95)], fill=255)
    x += int(r * .85)
m = m.filter(ImageFilter.GaussianBlur(2))
body = Image.new("RGBA", cal.size)
body.paste(vgrad(cal.width, 130, (255, 255, 255), (190, 214, 255)), (0, M - 65))
cal.paste(body, (0, 0), m)

# Christmas lights on the red frame (sides + bottom)
BULBS = [(255, 224, 70), (90, 255, 150), (90, 210, 255), (255, 120, 220)]
spots = []
for k in range(8):
    y = M + 130 + k * (CH - 210) / 7
    spots += [(M + 39, y), (M + CW - 39, y)]
for k in range(8):
    spots.append((M + 120 + k * (CW - 240) / 7, M + CH - 39))
for k, (bx, by) in enumerate(spots):
    col = BULBS[k % 4]
    glow(cal, int(bx), int(by), 62, col, .95)
    ImageDraw.Draw(cal).ellipse([bx - 15, by - 15, bx + 15, by + 15], fill=col + (255,))
    ImageDraw.Draw(cal).ellipse([bx - 8, by - 10, bx + 1, by - 1], fill=(255, 255, 255, 255))

TILT = -3
cal = cal.rotate(TILT, Image.BICUBIC)
paste_c(img, cal, CAL_X, CAL_Y, shadow=34)

# ---------------------------------------------------------------- open door 1


def on_board(px, py):
    """board pixel -> canvas position (after the tilt)"""
    dx, dy = px - (CW / 2 + M), py - (CH / 2 + M)
    a = math.radians(-TILT)
    return CAL_X + dx * math.cos(a) - dy * math.sin(a), CAL_Y + dx * math.sin(a) + dy * math.cos(a)


hole = [on_board(gx + a * cw, gy + b * ch) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
hx, hy = sum(p[0] for p in hole) / 4, sum(p[1] for p in hole) / 4
door = [hole[0], (hole[0][0] - 135, hole[0][1] - 52), (hole[3][0] - 135, hole[3][1] + 46), hole[3]]
dl = Image.new("RGBA", img.size, (0, 0, 0, 0))
dd = ImageDraw.Draw(dl)
dd.polygon(door, fill=(236, 40, 70, 255))
dd.line(door + [door[0]], fill=(255, 214, 90, 255), width=13, joint="curve")
hx, hy = int(hx), int(hy)
glow(img, hx, hy, 400, (255, 200, 40), .95)
rays(img, hx, hy, 560, 14, (255, 236, 120), 170, .12)
glow(img, hx, hy, 190, (255, 255, 225), 1.0)
img.alpha_composite(dl)

gift = art("Renders", "Presents", "Render_Present_Legendary_Gold.png")
gift = gift.crop(gift.getbbox())
gift = gift.resize((255, int(gift.height * 255 / gift.width)), Image.LANCZOS)
a = gift.getchannel("A")
gift = ImageEnhance.Color(ImageEnhance.Brightness(gift).enhance(1.15)).enhance(1.3)
gift.putalpha(a)
pad = Image.new("RGBA", (gift.width + 80, gift.height + 80), (0, 0, 0, 0))
pad.paste(gift, (40, 40))
pad = pad.rotate(10, Image.BICUBIC, expand=True)
rim = pad.getchannel("A").filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(2))
st = Image.new("RGBA", pad.size, (255, 255, 255, 0))
st.putalpha(rim)
st.alpha_composite(pad)
paste_c(img, st, hx - 14, hy - 22, shadow=14)

# ---------------------------------------------------------------- character (cut out of our own thumbnail)
# outline traced on a grid: x = gx / 2, y = gy / 2 + 230 on the 2000 px wide thumbnail
OUTLINE = [(745, 95), (745, 50), (775, 25), (815, 22), (850, 38), (878, 70), (900, 52), (960, 45), (1020, 62),
           (1080, 72), (1150, 82), (1220, 120), (1280, 170), (1330, 235), (1355, 300), (1365, 370), (1360, 440),
           (1340, 500), (1320, 545), (1285, 540), (1275, 620), (1262, 645), (1215, 648), (1200, 690), (1170, 755),
           (1230, 775), (1290, 822), (1325, 820), (1350, 790), (1385, 758), (1430, 748), (1475, 762), (1505, 800),
           (1520, 820), (1570, 820), (1610, 840), (1637, 880), (1632, 925), (1605, 955), (1550, 962), (1538, 1000),
           (1525, 1040), (1395, 1058), (1385, 1135), (1330, 1125), (1235, 1100), (1215, 1130), (1115, 1138),
           (1092, 1205), (1170, 1240), (1222, 1290), (1215, 1330), (1155, 1440), (1200, 1490), (1235, 1560),
           (1245, 1640), (1245, 1700), (15, 1700), (30, 1620), (100, 1440), (140, 1375), (200, 1342), (290, 1340),
           (258, 1290), (300, 1220), (335, 1100), (290, 1040), (245, 965), (250, 880), (275, 800), (320, 745),
           (370, 710), (440, 694), (520, 700), (590, 712), (535, 670), (530, 655), (497, 645), (500, 590),
           (470, 585), (430, 565), (388, 525), (395, 490), (428, 440), (408, 385), (415, 310), (440, 240),
           (490, 170), (560, 120), (640, 92), (700, 85)]
thumb = art("Renders", "Thumbnails", "Thumb_AncientOpening.png")
k = thumb.width / 2000
mask = Image.new("L", thumb.size, 0)
ImageDraw.Draw(mask).polygon([(a / 2 * k, (b / 2 + 230) * k) for a, b in OUTLINE], fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(5)).point(lambda v: max(0, min(255, (v - 110) * 5)))
thumb.putalpha(mask)
hero = thumb.crop(mask.getbbox())
HERO_H = 900
hero = hero.resize((int(hero.width * HERO_H / hero.height), HERO_H), Image.LANCZOS)
box = Image.new("RGBA", (hero.width + 120, hero.height + 120), (0, 0, 0, 0))
box.paste(hero, (60, 60))
rim = box.getchannel("A").filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(2))
st = Image.new("RGBA", box.size, (255, 255, 255, 0))
st.putalpha(rim)
st.alpha_composite(box)
glow(img, 450, 960, 620, (255, 120, 255), .8)
paste_c(img, st, 440, 975)

snow_bank(img, 1352, 20, [(255, 255, 255), (205, 222, 255)], 5)

# ---------------------------------------------------------------- texts
t1 = fit_text("ADVENT", 1130, [(255, 255, 255), (170, 226, 255)], 26, inner=(40, 130, 255), depth=18)
t2 = fit_text("CALENDAR", 1440, [(255, 250, 140), (255, 178, 20), (255, 120, 10)], 26, inner=(190, 40, 0), depth=18)
t1, t2 = t1.rotate(2.5, Image.BICUBIC, expand=True), t2.rotate(2.5, Image.BICUBIC, expand=True)
paste_c(img, t1, 640, 175, shadow=16)
paste_c(img, t2, 770, 425, shadow=16)

# "OUT NOW!" star burst
BX, BY = 1165, 830
star = Image.new("RGBA", img.size, (0, 0, 0, 0))
sd = ImageDraw.Draw(star)


def burst(rx, ry, col, n=18, dip=.86):
    pts = []
    for j in range(n * 2):
        f = 1 if j % 2 == 0 else dip
        a = j * math.pi / n
        pts.append((BX + rx * f * math.cos(a), BY + ry * f * math.sin(a)))
    sd.polygon(pts, fill=col)


burst(372, 232, (70, 0, 24, 255))
burst(354, 216, (255, 255, 255, 255))
burst(334, 198, (236, 24, 56, 255))
glow(img, BX, BY, 480, (255, 220, 90), .8)
img.alpha_composite(star)
on = fit_text("OUT NOW!", 590, [(255, 255, 255), (255, 240, 150)], 15, edge=(90, 0, 24), depth=10)
paste_c(img, on.rotate(5, Image.BICUBIC, expand=True), BX, BY)

# VIP bar
PX, PY, PW, PH = 712, 1120, 900, 220
plate(img, PX - 12, PY - 8, PW + 24, PH + 34, 74, (30, 4, 62), (30, 4, 62))
plate(img, PX, PY, PW, PH, 64, (255, 236, 120), (255, 160, 20))
plate(img, PX + 13, PY + 13, PW - 26, PH - 26, 52, (168, 62, 246), (92, 18, 186))
l1 = fit_text("OPEN ALL 24 GIFTS =", 560, [(255, 255, 255), (236, 216, 255)], 9, depth=6)
l2 = fit_text("30 DAYS FREE VIP!", 610, [(255, 250, 140), (255, 176, 20)], 12, depth=8)
paste_c(img, l1, PX + 562, PY + 66)
paste_c(img, l2, PX + 562, PY + 146)
crown = art("Assets", "UI", "Shop", "Shop_Crown.png")
crown = crown.crop((0, 0, 512, 410))
crown = crown.resize((270, int(270 * 410 / 512)), Image.LANCZOS)
paste_c(img, crown, PX + 108, PY + 92)

# sparkles
sp = art("Assets", "UI", "Shop", "T_Shop_Sparkle.png")
sp = sp.crop(sp.getbbox())
for x, y, s in ((1500, 170, 130), (1330, 80, 80), (95, 560, 100), (2700, 110, 120),
                (2730, 1230, 110), (60, 70, 90)):
    tint = Image.new("RGBA", sp.size, (255, 240, 150, 0))
    tint.putalpha(sp.getchannel("A"))
    glow(img, x, y, s, (255, 220, 90), .6)
    paste_c(img, tint.resize((s, int(s * sp.height / sp.width)), Image.LANCZOS), x, y)
    paste_c(img, sp.resize((int(s * .6), int(s * .6 * sp.height / sp.width)), Image.LANCZOS), x, y)

out = os.path.join(OUT, "Announcement_AdventCalendar_930x480.png")
img.convert("RGB").resize((930, 480), Image.LANCZOS).filter(ImageFilter.UnsharpMask(0.8, 60, 2)).save(out, optimize=True)
img.convert("RGB").save(out.replace("930x480", "2790x1440"), optimize=True)
print(out, os.path.getsize(out) // 1024, "KB")
