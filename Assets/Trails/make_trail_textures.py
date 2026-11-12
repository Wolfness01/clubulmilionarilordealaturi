# Builds the trail textures (Trail: image X = along the trail, Y = across the width) and one particle texture.
# Most are white/grey and get their colour from Trail.Color; Stripes and Lights are already coloured.
# Run: python make_trail_textures.py   (needs Pillow)
import math
import os
import random
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 256, 128


def band_alpha(y, power=1.6):
    """1 in the middle of the width, 0 at the edges."""
    t = abs((y + 0.5) / H * 2 - 1)
    return max(0.0, 1 - t) ** power


def soft_band(path):
    img = Image.new("RGBA", (W, H))
    px = img.load()
    for y in range(H):
        a = int(255 * band_alpha(y))
        for x in range(W):
            px[x, y] = (255, 255, 255, a)
    img.save(path)


def stripes(path):
    img = Image.new("RGBA", (W, H))
    px = img.load()
    for y in range(H):
        a = int(255 * min(1, band_alpha(y, 0.6) * 1.6))
        for x in range(W):
            red = ((x + y) // 32) % 2 == 0
            px[x, y] = (215, 25, 40, a) if red else (255, 255, 255, a)
    img.save(path)


def lights(path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    pts = [(x, H / 2 + math.sin(x / W * math.tau) * 14) for x in range(0, W + 1, 4)]
    d.line(pts, fill=(30, 90, 40, 255), width=5)
    bulbs = [(32, (255, 50, 50)), (96, (255, 210, 60)), (160, (60, 230, 90)), (224, (70, 150, 255))]
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    for x, c in bulbs:
        y = H / 2 + math.sin(x / W * math.tau) * 14
        g.ellipse((x - 26, y - 26, x + 26, y + 26), fill=c + (150,))
    glow = glow.filter(ImageFilter.GaussianBlur(10))
    img = Image.alpha_composite(glow, img)
    d = ImageDraw.Draw(img)
    for x, c in bulbs:
        y = H / 2 + math.sin(x / W * math.tau) * 14
        d.rectangle((x - 5, y - 16, x + 5, y - 8), fill=(170, 170, 170, 255))
        d.ellipse((x - 11, y - 10, x + 11, y + 18), fill=c + (255,))
        d.ellipse((x - 5, y - 4, x + 1, y + 4), fill=(255, 255, 255, 220))
    img.save(path)


def ribbon(path):
    img = Image.new("RGBA", (W, H))
    px = img.load()
    for y in range(H):
        t = abs((y + 0.5) / H * 2 - 1)
        if t > 0.8:
            v, a = 255, 255 * (1 - (t - 0.8) / 0.2)       # bright edge
        elif t > 0.65:
            v, a = 255, 255                               # edge band
        else:
            v, a = 175 + int(60 * (1 - t / 0.65) ** 3), 255  # face with a centre sheen
        for x in range(W):
            shine = 40 if (x + 2 * y) % 128 < 18 else 0
            px[x, y] = (min(255, v + shine),) * 3 + (int(a),)
    img.save(path)


def stars(path):
    random.seed(7)
    img = Image.new("RGBA", (W, H))
    px = img.load()
    for y in range(H):
        a = int(150 * band_alpha(y, 2))
        for x in range(W):
            px[x, y] = (255, 255, 255, a)
    d = ImageDraw.Draw(img)
    for _ in range(14):
        x, y, r = random.randint(8, W - 8), random.randint(20, H - 20), random.randint(4, 9)
        d.polygon([(x, y - r * 2), (x + r * 0.5, y), (x, y + r * 2), (x - r * 0.5, y)], fill=(255, 255, 255, 255))
        d.polygon([(x - r * 2, y), (x, y + r * 0.5), (x + r * 2, y), (x, y - r * 0.5)], fill=(255, 255, 255, 255))
    img.save(path)


def flame(path):
    random.seed(3)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for _ in range(26):
        y = random.gauss(H / 2, H / 7)
        x = random.randint(-40, W)
        ln = random.randint(50, 120)
        th = random.randint(8, 20)
        d.ellipse((x, y - th / 2, x + ln, y + th / 2), fill=(255, 255, 255, random.randint(120, 230)))
    img = img.filter(ImageFilter.GaussianBlur(5))
    # wrap the left/right overflow so the tile repeats seamlessly
    img.save(path)


def streaks(path):
    random.seed(5)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for _ in range(18):
        y = random.randint(10, H - 10)
        x = random.randint(-60, W)
        ln = random.randint(80, 200)
        d.line((x, y, x + ln, y + random.randint(-6, 6)), fill=(255, 255, 255, random.randint(90, 220)), width=random.randint(2, 5))
    img = img.filter(ImageFilter.GaussianBlur(1.5))
    img.save(path)


def frost(path):
    random.seed(9)
    img = Image.new("RGBA", (W, H))
    px = img.load()
    for y in range(H):
        a = int(120 * band_alpha(y, 1.2))
        for x in range(W):
            px[x, y] = (255, 255, 255, a)
    d = ImageDraw.Draw(img)
    for _ in range(16):
        x, y = random.randint(0, W), random.randint(24, H - 24)
        h = random.randint(14, 34)
        w = random.randint(6, 12)
        up = random.random() < 0.5
        tip = y - h if up else y + h
        d.polygon([(x - w, y), (x + w, y), (x, tip)], fill=(255, 255, 255, 235))
    img.save(path)


def present(path):
    img = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle((18, 46, 110, 118), fill=(255, 255, 255, 255))            # box
    d.rectangle((12, 32, 116, 50), fill=(235, 235, 235, 255))             # lid
    d.rectangle((56, 32, 72, 118), fill=(150, 150, 150, 255))             # ribbon
    d.ellipse((34, 10, 64, 36), outline=(150, 150, 150, 255), width=8)    # bow
    d.ellipse((64, 10, 94, 36), outline=(150, 150, 150, 255), width=8)
    img.save(path)


if __name__ == "__main__":
    soft_band(os.path.join(OUT, "T_Trail_Soft.png"))
    stripes(os.path.join(OUT, "T_Trail_Stripes.png"))
    lights(os.path.join(OUT, "T_Trail_Lights.png"))
    ribbon(os.path.join(OUT, "T_Trail_Ribbon.png"))
    stars(os.path.join(OUT, "T_Trail_Stars.png"))
    flame(os.path.join(OUT, "T_Trail_Flame.png"))
    streaks(os.path.join(OUT, "T_Trail_Streaks.png"))
    frost(os.path.join(OUT, "T_Trail_Frost.png"))
    present(os.path.join(OUT, "T_VFX_Present.png"))
    print("done")
