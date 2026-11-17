# Draws the achievement badge icons (512x512 PNG, Roblox crops badges to a circle).
# Run: python make_badges.py   -> Assets/Badges/Badge_<Id>.png
import math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PACK = os.path.join(HERE, "..", "..", "Packs", "Free Icon Pack 3.0.1 (Basic)")
FONT = "C:/Windows/Fonts/ariblk.ttf"
S = 512

BADGES = [
    # id, icon path in pack, inner colour, outer colour, label
    ("FirstHeist",    "Item/Gift/256px/Red Gift 1st Outline 256px.png",       (255, 90, 90),  (120, 10, 30),  None),
    ("StickyFingers", "Item/Gift/256px/Green Gift 1st Outline 256px.png",     (90, 230, 120), (10, 90, 50),   "100"),
    ("MasterThief",   "Item/Crown/256px/Crown 1st Outline 256px.png",         (255, 220, 90), (150, 70, 0),   "1,000"),
    ("CloseCall",     "Main/Lighting/256px/Red Lighting 1st Outline 256px.png", (255, 170, 60), (140, 30, 0), None),
    ("Untouchable",   "Item/Shield/256px/Shield 1st Outline 256px.png",       (120, 200, 255), (20, 40, 130), None),
]


def radial(inner, outer):
    img = Image.new("RGBA", (S, S))
    px = img.load()
    c = S / 2
    for y in range(S):
        for x in range(S):
            d = min(1, math.hypot(x - c, y - c * 0.85) / (S * 0.62))
            px[x, y] = tuple(int(inner[i] + (outer[i] - inner[i]) * d) for i in range(3)) + (255,)
    return img


def rays(color):
    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    c = S / 2
    for i in range(12):
        a = i * math.pi * 2 / 12
        w = math.pi / 22
        pts = [(c, c), (c + math.cos(a - w) * S, c + math.sin(a - w) * S), (c + math.cos(a + w) * S, c + math.sin(a + w) * S)]
        d.polygon(pts, fill=color + (38,))
    return layer.filter(ImageFilter.GaussianBlur(3))


def sparkles(seed):
    rnd = random.Random(seed)
    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for _ in range(16):
        x, y = rnd.uniform(70, S - 70), rnd.uniform(70, S - 70)
        if math.hypot(x - S / 2, y - S / 2) < 150:
            continue
        r = rnd.uniform(4, 11)
        d.polygon([(x, y - r * 2), (x + r * 0.45, y - r * 0.45), (x + r * 2, y), (x + r * 0.45, y + r * 0.45),
                   (x, y + r * 2), (x - r * 0.45, y + r * 0.45), (x - r * 2, y), (x - r * 0.45, y - r * 0.45)],
                  fill=(255, 255, 255, rnd.randint(150, 230)))
    return layer


def build(bid, icon, inner, outer, label):
    img = radial(inner, outer)
    img.alpha_composite(rays((255, 255, 255)))
    img.alpha_composite(sparkles(bid))
    # glow behind icon
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((126, 110, 386, 370), fill=(255, 255, 230, 120))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(40)))
    # icon + soft shadow
    ic = Image.open(os.path.join(PACK, icon)).convert("RGBA")
    size = 300 if label is None else 270
    ic = ic.resize((size, size), Image.LANCZOS)
    ox, oy = (S - size) // 2, (S - size) // 2 - (0 if label is None else 30)
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sh = Image.new("RGBA", ic.size, (0, 0, 0, 0))
    sh.putalpha(ic.getchannel("A").point(lambda a: a * 0.45))
    shadow.paste(sh, (ox + 6, oy + 12), sh)
    img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(8)))
    img.alpha_composite(ic, (ox, oy))
    # count ribbon
    if label:
        d = ImageDraw.Draw(img)
        font = ImageFont.truetype(FONT, 76 if len(label) <= 3 else 62)
        tw = d.textlength(label, font=font)
        pw, ph = tw + 70, 96
        x0, y0 = (S - pw) / 2, 356
        d.rounded_rectangle((x0, y0 + 6, x0 + pw, y0 + ph + 6), radius=30, fill=(20, 10, 40, 255))
        d.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), radius=30, fill=(40, 30, 80, 255), outline=(255, 215, 80, 255), width=6)
        d.text((S / 2, y0 + ph / 2), label, font=font, anchor="mm", fill=(255, 230, 110, 255),
               stroke_width=5, stroke_fill=(30, 15, 50, 255))
    # gold rim (inside the circle Roblox keeps)
    rim = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rim)
    rd.ellipse((10, 10, S - 10, S - 10), outline=(120, 70, 0, 255), width=26)
    rd.ellipse((14, 14, S - 14, S - 14), outline=(255, 205, 70, 255), width=16)
    rd.ellipse((20, 20, S - 20, S - 20), outline=(255, 245, 180, 255), width=4)
    img.alpha_composite(rim)
    # cut to a circle
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).ellipse((4, 4, S - 4, S - 4), fill=255)
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    path = os.path.join(HERE, "Badge_%s.png" % bid)
    out.save(path)
    return path


if __name__ == "__main__":
    for b in BADGES:
        print(build(*b))
