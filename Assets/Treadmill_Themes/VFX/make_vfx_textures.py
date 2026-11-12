# Builds the treadmill particle textures (white on transparent, tinted by ParticleEmitter.Color in Studio).
# Run: python make_vfx_textures.py   (needs Pillow)
import math
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
S = 128


def new():
    return Image.new("RGBA", (S, S), (0, 0, 0, 0))


def glow(img, radius=6, strength=1.0):
    """Adds a soft glow under the shape (keeps the sharp shape on top)."""
    a = img.split()[3].filter(ImageFilter.GaussianBlur(radius))
    a = a.point(lambda v: int(min(255, v * strength)))
    g = Image.new("RGBA", img.size, (255, 255, 255, 0))
    g.putalpha(a)
    return Image.alpha_composite(g, img)


def font(size):
    for name in ("consolab.ttf", "consola.ttf", "courbd.ttf", "arialbd.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def digit(ch, path):
    img = new()
    d = ImageDraw.Draw(img)
    f = font(104)
    box = d.textbbox((0, 0), ch, font=f)
    w, h = box[2] - box[0], box[3] - box[1]
    d.text(((S - w) / 2 - box[0], (S - h) / 2 - box[1]), ch, font=f, fill=(255, 255, 255, 255))
    glow(img, 5, 0.9).save(path)


def coin(path):
    img = new()
    d = ImageDraw.Draw(img)
    d.ellipse((6, 6, S - 6, S - 6), fill=(255, 255, 255, 255))           # rim (bright)
    d.ellipse((16, 16, S - 16, S - 16), fill=(185, 185, 185, 255))       # face (darker -> deeper gold)
    d.ellipse((22, 22, S - 22, S - 22), outline=(235, 235, 235, 255), width=3)
    f = font(70)
    box = d.textbbox((0, 0), "$", font=f)
    w, h = box[2] - box[0], box[3] - box[1]
    d.text(((S - w) / 2 - box[0], (S - h) / 2 - box[1]), "$", font=f, fill=(255, 255, 255, 255))
    d.ellipse((30, 24, 52, 40), fill=(255, 255, 255, 200))               # shine
    img.save(path)


def hexagon(path, width=9):
    img = new()
    d = ImageDraw.Draw(img)
    r = S / 2 - 12
    pts = [(S / 2 + r * math.cos(math.radians(60 * i + 30)), S / 2 + r * math.sin(math.radians(60 * i + 30))) for i in range(6)]
    d.line(pts + [pts[0]], fill=(255, 255, 255, 255), width=width, joint="curve")
    glow(img, 6, 1.2).save(path)


def ring(path, width=7):
    img = new()
    d = ImageDraw.Draw(img)
    d.ellipse((10, 10, S - 10, S - 10), outline=(255, 255, 255, 255), width=width)
    glow(img, 5, 1.1).save(path)


def glitch(path):
    img = new()
    d = ImageDraw.Draw(img)
    bars = [(8, 18, 92, 30), (30, 40, 120, 48), (4, 58, 70, 72), (50, 80, 124, 88), (14, 98, 104, 110)]
    for b in bars:
        d.rectangle(b, fill=(255, 255, 255, 255))
    img.save(path)


def bolt(path):
    img = new()
    d = ImageDraw.Draw(img)
    pts = [(74, 4), (34, 70), (60, 70), (46, 124), (96, 50), (68, 50), (88, 4)]
    d.polygon(pts, fill=(255, 255, 255, 255))
    glow(img, 6, 1.3).save(path)


def twinkle(path):
    img = new()
    d = ImageDraw.Draw(img)
    c = S / 2
    for ang, ln, wd in ((0, 60, 9), (90, 60, 9), (45, 30, 5), (135, 30, 5)):
        a = math.radians(ang)
        dx, dy = math.cos(a), math.sin(a)
        px, py = -dy, dx
        d.polygon([(c + dx * ln, c + dy * ln), (c + px * wd, c + py * wd), (c - dx * ln, c - dy * ln), (c - px * wd, c - py * wd)],
                  fill=(255, 255, 255, 255))
    d.ellipse((c - 10, c - 10, c + 10, c + 10), fill=(255, 255, 255, 255))
    glow(img, 7, 1.0).save(path)


def soft(path):
    img = new()
    px = img.load()
    for y in range(S):
        for x in range(S):
            r = math.hypot(x - S / 2 + 0.5, y - S / 2 + 0.5) / (S / 2)
            a = max(0.0, 1 - r) ** 2
            px[x, y] = (255, 255, 255, int(255 * a))
    img.save(path)


def bubble(path):
    img = new()
    d = ImageDraw.Draw(img)
    d.ellipse((8, 8, S - 8, S - 8), fill=(255, 255, 255, 40), outline=(255, 255, 255, 230), width=6)
    d.ellipse((30, 26, 56, 46), fill=(255, 255, 255, 230))
    d.ellipse((60, 30, 68, 38), fill=(255, 255, 255, 200))
    img.save(path)


def snowflake(path):
    img = new()
    d = ImageDraw.Draw(img)
    c = S / 2
    for i in range(6):
        a = math.radians(60 * i + 90)
        dx, dy = math.cos(a), math.sin(a)
        d.line((c, c, c + dx * 56, c + dy * 56), fill=(255, 255, 255, 255), width=7)
        for t, ln in ((0.5, 18), (0.78, 12)):
            bx, by = c + dx * 56 * t, c + dy * 56 * t
            for s in (-1, 1):
                b = a + s * math.radians(45)
                d.line((bx, by, bx + math.cos(b) * ln, by + math.sin(b) * ln), fill=(255, 255, 255, 255), width=5)
    d.ellipse((c - 9, c - 9, c + 9, c + 9), fill=(255, 255, 255, 255))
    glow(img, 4, 0.8).save(path)


def heart(path):
    img = new()
    d = ImageDraw.Draw(img)
    pts = []
    for i in range(200):
        t = math.tau * i / 200
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((S / 2 + x * 3.4, S / 2 - y * 3.4 - 4))
    d.polygon(pts, fill=(255, 255, 255, 255))
    d.ellipse((34, 34, 50, 48), fill=(255, 255, 255, 255))
    glow(img, 5, 0.8).save(path)


def star5(path):
    img = new()
    d = ImageDraw.Draw(img)
    pts = []
    for i in range(10):
        r = 58 if i % 2 == 0 else 24
        a = math.radians(-90 + 36 * i)
        pts.append((S / 2 + math.cos(a) * r, S / 2 + 4 + math.sin(a) * r))
    d.polygon(pts, fill=(255, 255, 255, 255))
    glow(img, 6, 1.0).save(path)


def candy(path):
    img = new()
    d = ImageDraw.Draw(img)
    d.polygon([(8, 40), (40, 64), (8, 88)], fill=(255, 255, 255, 255))
    d.polygon([(S - 8, 40), (S - 40, 64), (S - 8, 88)], fill=(255, 255, 255, 255))
    d.ellipse((32, 36, S - 32, S - 36), fill=(255, 255, 255, 255))
    for x in (46, 62, 78):                                           # stripes (darker -> two-tone when tinted)
        d.line((x, 38, x + 10, 90), fill=(170, 170, 170, 255), width=6)
    d.ellipse((32, 36, S - 32, S - 36), outline=(255, 255, 255, 255), width=3)
    img.save(path)


def swirl(path):
    img = new()
    d = ImageDraw.Draw(img)
    d.ellipse((8, 8, S - 8, S - 8), fill=(255, 255, 255, 255))
    pts = []
    for i in range(240):
        t = i / 240 * math.tau * 3
        r = 4 + t * 3.0
        pts.append((S / 2 + math.cos(t) * r, S / 2 + math.sin(t) * r))
    d.line(pts, fill=(160, 160, 160, 255), width=9, joint="curve")
    img.save(path)


def radiation(path):
    img = new()
    d = ImageDraw.Draw(img)
    c = S / 2
    for k in range(3):
        start = -90 + 120 * k - 30
        d.pieslice((c - 58, c - 58, c + 58, c + 58), start, start + 60, fill=(255, 255, 255, 255))
    d.ellipse((c - 20, c - 20, c + 20, c + 20), fill=(0, 0, 0, 0))
    d.ellipse((c - 12, c - 12, c + 12, c + 12), fill=(255, 255, 255, 255))
    glow(img, 5, 0.9).save(path)


def skull(path):
    img = new()
    d = ImageDraw.Draw(img)
    d.ellipse((20, 10, S - 20, 96), fill=(255, 255, 255, 255))
    d.rounded_rectangle((38, 70, S - 38, 116), 8, fill=(255, 255, 255, 255))
    d.ellipse((34, 44, 58, 70), fill=(0, 0, 0, 0))
    d.ellipse((70, 44, 94, 70), fill=(0, 0, 0, 0))
    d.polygon([(64, 74), (58, 86), (70, 86)], fill=(0, 0, 0, 0))
    for x in (50, 64, 78):
        d.line((x, 96, x, 116), fill=(0, 0, 0, 0), width=4)
    glow(img, 5, 0.8).save(path)


def fish(path):
    img = new()
    d = ImageDraw.Draw(img)
    d.ellipse((14, 38, 92, 90), fill=(255, 255, 255, 255))
    d.polygon([(84, 64), (122, 36), (122, 92)], fill=(255, 255, 255, 255))
    d.polygon([(44, 40), (62, 22), (70, 42)], fill=(255, 255, 255, 255))
    d.ellipse((30, 54, 42, 66), fill=(60, 60, 60, 255))
    img.save(path)


if __name__ == "__main__":
    for fn, name in ((bubble, "Bubble"), (snowflake, "Snowflake"), (heart, "Heart"), (star5, "Star"), (candy, "Candy"),
                     (swirl, "Swirl"), (radiation, "Radiation"), (skull, "Skull"), (fish, "Fish")):
        fn(os.path.join(OUT, "T_VFX_" + name + ".png"))
    # head pointing up: with Orientation = VelocityParallel the texture's up follows the velocity, so fish swim head first
    Image.open(os.path.join(OUT, "T_VFX_Fish.png")).rotate(-90).save(os.path.join(OUT, "T_VFX_FishUp.png"))
    digit("0", os.path.join(OUT, "T_VFX_Zero.png"))
    digit("1", os.path.join(OUT, "T_VFX_One.png"))
    coin(os.path.join(OUT, "T_VFX_Coin.png"))
    hexagon(os.path.join(OUT, "T_VFX_Hex.png"))
    ring(os.path.join(OUT, "T_VFX_Ring.png"))
    glitch(os.path.join(OUT, "T_VFX_Glitch.png"))
    bolt(os.path.join(OUT, "T_VFX_Bolt.png"))
    twinkle(os.path.join(OUT, "T_VFX_Twinkle.png"))
    soft(os.path.join(OUT, "T_VFX_Soft.png"))
    print("done")
