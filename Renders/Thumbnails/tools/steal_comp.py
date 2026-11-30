"""Steal a Present! thumbnails: CTR pack sky + effects behind/in front of the Blender renders, big Impact type.
Run:  python -P steal_comp.py <CTR pack folder> <renders folder> <out folder> <polar|penguins|walrus|all>"""
import json, math, os, random, sys
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT, REN, OUT, WHICH = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
W, H = 1920, 1080
IMPACT = "C:/Windows/Fonts/impact.ttf"
LAYERS = json.load(open(os.path.join(ROOT, "layers", "layers.json")))["layers"]
RAINBOW = [(255, 70, 90), (255, 160, 40), (255, 235, 60), (90, 230, 110), (60, 190, 255), (170, 110, 255)]


def layer(i):
    m = LAYERS[str(i)]
    im = Image.open(os.path.join(ROOT, "layers", m["file"])).convert("RGBA")
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    c.paste(im, (m["x"], m["y"]))
    return c


def sticker(i):
    im = layer(i)
    return im.crop(im.getbbox())


def render(name):
    return Image.open(os.path.join(REN, name + ".png")).convert("RGBA").resize((W, H), Image.LANCZOS)


def over(base, im, xy=(0, 0), opacity=1.0):
    if opacity < 1:
        im = im.copy()
        im.putalpha(im.getchannel("A").point(lambda a: int(a * opacity)))
    base.alpha_composite(im, (int(xy[0]), int(xy[1])))


def put(base, im, cx, cy, width, rot=0, opacity=1.0, flip=False, shadow=True):
    s = im.resize((int(width), int(im.height * width / im.width)), Image.LANCZOS)
    if flip:
        s = s.transpose(Image.FLIP_LEFT_RIGHT)
    if rot:
        s = s.rotate(rot, expand=True, resample=Image.BICUBIC)
    if shadow:
        sh = Image.new("RGBA", s.size, (0, 0, 0, 0))
        sh.putalpha(s.getchannel("A").point(lambda a: int(a * 0.45)))
        sh = sh.filter(ImageFilter.GaussianBlur(10))
        over(base, sh, (cx - s.width / 2 + 8, cy - s.height / 2 + 12), opacity)
    over(base, s, (cx - s.width / 2, cy - s.height / 2), opacity)


def tint(im, rgb):
    """Recolour a white effect layer, keeping its alpha (and its brightness as alpha when it sits on black)."""
    out = Image.new("RGBA", im.size, rgb + (0,))
    out.putalpha(im.getchannel("A"))
    return out


def screen(base, im, opacity=1.0):
    rgb = Image.new("RGB", (W, H), (0, 0, 0))
    rgb.paste(im.convert("RGB").resize((W, H)), (0, 0), im.getchannel("A").resize((W, H)))
    if opacity < 1:
        rgb = ImageEnhance.Brightness(rgb).enhance(opacity)
    base.paste(ImageChops.screen(base.convert("RGB"), rgb), (0, 0))


def gradient(size, stops, top, height):
    """Vertical gradient through any number of colour stops, between rows top and top+height."""
    g = Image.new("RGBA", size)
    d = ImageDraw.Draw(g)
    n = len(stops) - 1
    for y in range(size[1]):
        k = min(1, max(0, (y - top) / max(1, height))) * n
        i = min(n - 1, int(k))
        f = k - i
        c = tuple(int(stops[i][j] + (stops[i + 1][j] - stops[i][j]) * f) for j in range(3))
        d.line([(0, y), (size[0], y)], fill=c + (255,))
    return g


def words(base, text, cx, cy, size, fill=(255, 255, 255), stroke=(0, 0, 0), sw=None, rot=0, grad=None, shear=0.12,
          inner=None, glow=None, track=0):
    """Headline type: fat, outlined, leaning, hard shadow. grad = list of colour stops (top to bottom).
    inner = a second, thinner rim colour inside the black one; glow = soft coloured light behind the word."""
    font = ImageFont.truetype(IMPACT, size)
    sw = sw or max(8, size // 8)
    tmp = ImageDraw.Draw(base)
    box = tmp.textbbox((0, 0), text, font=font, stroke_width=sw)
    tw, th = box[2] - box[0] + 40, box[3] - box[1] + 40
    pad = 60
    tile = Image.new("RGBA", (tw + pad * 2, th + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(tile)
    org = (pad + 20 - box[0], pad + 20 - box[1])
    if glow:
        gl = Image.new("RGBA", tile.size, (0, 0, 0, 0))
        ImageDraw.Draw(gl).text(org, text, font=font, fill=glow + (255,), stroke_width=sw * 2, stroke_fill=glow + (255,))
        tile.alpha_composite(gl.filter(ImageFilter.GaussianBlur(size / 7)))
    d.text((org[0] + size // 18, org[1] + size // 13), text, font=font, fill=(0, 0, 0, 255), stroke_width=sw, stroke_fill=(0, 0, 0, 255))
    d.text(org, text, font=font, fill=fill + (255,), stroke_width=sw, stroke_fill=stroke + (255,))
    if inner:
        d.text(org, text, font=font, fill=fill + (255,), stroke_width=max(2, sw // 3), stroke_fill=inner + (255,))
    if grad:
        face = Image.new("L", tile.size, 0)
        ImageDraw.Draw(face).text(org, text, font=font, fill=255)
        bb = face.getbbox()
        g = gradient(tile.size, grad, bb[1], bb[3] - bb[1])
        tile.paste(g, (0, 0), face)
        # a white shine across the top half of the letters
        shine = Image.new("L", tile.size, 0)
        sd = ImageDraw.Draw(shine)
        sd.rectangle([0, bb[1], tile.width, bb[1] + (bb[3] - bb[1]) * 0.42], fill=70)
        shine = ImageChops.multiply(shine, face)
        tile.paste(Image.new("RGBA", tile.size, (255, 255, 255, 255)), (0, 0), shine)
    if shear:
        tile = tile.transform(tile.size, Image.AFFINE, (1, shear, -shear * tile.height / 2, 0, 1, 0), resample=Image.BICUBIC)
    if rot:
        tile = tile.rotate(rot, expand=True, resample=Image.BICUBIC)
    over(base, tile, (cx - tile.width / 2, cy - tile.height / 2))


def rays(base, cx, cy, size, color, opacity, which=85, spin=0):
    r = sticker(which).resize((size, size), Image.LANCZOS)
    if spin:
        r = r.rotate(spin, resample=Image.BICUBIC)
    over(base, tint(r, color), (cx - size / 2, cy - size / 2), opacity)


def rainbow_rays(base, cx, cy, size, opacity, which=85):
    """Rays layer coloured with a rainbow sweep around the centre."""
    r = sticker(which).resize((size, size), Image.LANCZOS)
    col = Image.new("RGBA", (size, size))
    px = col.load()
    n = len(RAINBOW)
    for y in range(0, size, 2):
        for x in range(0, size, 2):
            a = (math.atan2(y - size / 2, x - size / 2) / (2 * math.pi) + 0.5) * n
            i = int(a) % n
            f = a - int(a)
            c0, c1 = RAINBOW[i], RAINBOW[(i + 1) % n]
            c = tuple(int(c0[j] + (c1[j] - c0[j]) * f) for j in range(3)) + (255,)
            for dx in (0, 1):
                for dy in (0, 1):
                    if x + dx < size and y + dy < size:
                        px[x + dx, y + dy] = c
    col.putalpha(r.getchannel("A"))
    over(base, col, (cx - size / 2, cy - size / 2), opacity)


def glow_spot(base, cx, cy, r, color, opacity):
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([cx - r, cy - r, cx + r, cy + r], fill=color + (255,))
    g = g.filter(ImageFilter.GaussianBlur(r * 0.6))
    over(base, g, (0, 0), opacity)


def snow(base, n=170, seed=3, opacity=0.9, avoid=None):
    """Falling snow: soft round flakes, a few big blurry ones in front."""
    rnd = random.Random(seed)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for _ in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        r = rnd.choice([2.5, 3, 3.5, 4, 5, 6, 7])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rnd.randint(170, 255)))
    lay = lay.filter(ImageFilter.GaussianBlur(1.2))
    big = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(big)
    for _ in range(14):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        r = rnd.uniform(9, 16)
        bd.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 160))
    lay.alpha_composite(big.filter(ImageFilter.GaussianBlur(5)))
    over(base, lay, (0, 0), opacity)


def rim_light(sub, color, px=6, opacity=0.9):
    """A coloured edge glow behind a cut-out render so it pops off the sky."""
    a = sub.getchannel("A").filter(ImageFilter.MaxFilter(px * 2 + 1)).filter(ImageFilter.GaussianBlur(px))
    rim = Image.new("RGBA", sub.size, color + (0,))
    rim.putalpha(a.point(lambda v: int(v * opacity)))
    return rim


def grade(im, sat=1.25, con=1.08, bright=1.03):
    rgb = im.convert("RGB")
    rgb = ImageEnhance.Color(rgb).enhance(sat)
    rgb = ImageEnhance.Contrast(rgb).enhance(con)
    return ImageEnhance.Brightness(rgb).enhance(bright).convert("RGBA")


def vignette(im, strength=0.45):
    over(im, layer(78).resize((W, H)), (0, 0), strength)


def finish(im, name):
    os.makedirs(OUT, exist_ok=True)
    rgb = im.convert("RGB")
    rgb.save(os.path.join(OUT, name + ".png"))
    rgb.resize((768, 432), Image.LANCZOS).save(os.path.join(OUT, name + "_small.jpg"), quality=90)
    print("wrote", name)


def sky(i, darken=1.0, sat=1.0):
    s = layer(i).resize((W, H)).convert("RGB")
    if sat != 1:
        s = ImageEnhance.Color(s).enhance(sat)
    if darken != 1:
        s = ImageEnhance.Brightness(s).enhance(darken)
    return s.convert("RGBA")


# ---------------------------------------------------------------- thumbnails
def polar():
    base = sky(7, 1.0, 1.15)
    rays(base, 1280, 380, 1900, (255, 236, 150), 0.55)
    glow_spot(base, 1280, 360, 230, (255, 200, 90), 0.75)
    r = render("polar")
    over(base, rim_light(r, (255, 255, 255), 5, 0.85))
    over(base, r)
    screen(base, layer(96), 0.55)
    snow(base, 150, 7, 0.85)
    base = grade(base, 1.3, 1.1, 1.03)
    put(base, sticker(71), 1500, 330, 260, rot=-8)  # gold sparkles round the present
    put(base, sticker(71), 1080, 205, 170, rot=16)
    put(base, sticker(111), 470, 170, 230, rot=-14)  # !!! by the bear
    words(base, "GODLY!", 1570, 150, 150, grad=[(255, 248, 120), (255, 170, 30), (255, 110, 0)], rot=-6, glow=(255, 170, 40))
    words(base, "DON'T GET CAUGHT!", 960, 965, 190, grad=[(255, 255, 255), (170, 225, 255), (80, 170, 255)], rot=2, glow=(40, 120, 255))
    vignette(base, 0.45)
    finish(base, "Thumb_PolarBear")


def penguins():
    base = sky(14, 1.0, 1.05)
    rays(base, 1480, 420, 1800, (255, 255, 255), 0.5)
    r = render("penguins")
    over(base, rim_light(r, (255, 255, 255), 5, 0.8))
    over(base, r)
    screen(base, layer(96), 0.6)
    snow(base, 160, 11, 0.85)
    base = grade(base, 1.3, 1.1, 1.03)
    put(base, sticker(111), 1680, 160, 230, rot=12)  # !!! over the thief
    put(base, sticker(110), 215, 430, 120, rot=-12)
    put(base, sticker(117), 1110, 205, 380, rot=-18)  # arrow from the title to the thief
    words(base, "RUN!!", 520, 200, 300, grad=[(255, 245, 90), (255, 150, 0), (255, 60, 30)], rot=4, glow=(255, 120, 0))
    words(base, "5 VS 1", 960, 965, 200, grad=[(255, 255, 255), (170, 225, 255), (80, 170, 255)], rot=-2, glow=(40, 120, 255))
    vignette(base, 0.45)
    finish(base, "Thumb_PenguinSquad")


def walrus():
    base = sky(3, 1.0, 1.1)
    rainbow_rays(base, 900, 420, 2000, 0.45)
    glow_spot(base, 900, 330, 300, (190, 120, 255), 0.6)
    glow_spot(base, 1170, 850, 260, (255, 130, 230), 0.7)
    r = render("walrus")
    over(base, rim_light(r, (180, 220, 255), 6, 0.9))
    over(base, r)
    screen(base, layer(96), 0.4)
    snow(base, 130, 5, 0.8)
    base = grade(base, 1.3, 1.1, 1.04)
    put(base, sticker(72), 1390, 720, 200, rot=10)
    put(base, sticker(73), 990, 690, 150, rot=-10)
    put(base, sticker(71), 1350, 960, 150, rot=20)
    put(base, sticker(116), 1490, 590, 290, rot=180)  # arrow from the price down to the present
    words(base, "CELESTIAL PRESENT", 960, 110, 150, grad=RAINBOW, rot=0, glow=(200, 120, 255))
    words(base, "$700,000/s", 1600, 380, 120, grad=[(200, 255, 140), (60, 230, 70), (20, 160, 40)], rot=-5, glow=(40, 255, 90))
    vignette(base, 0.5)
    finish(base, "Thumb_GiantWalrus")


for name, fn in (("polar", polar), ("penguins", penguins), ("walrus", walrus)):
    if WHICH in (name, "all"):
        fn()
