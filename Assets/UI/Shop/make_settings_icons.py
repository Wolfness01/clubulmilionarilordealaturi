"""Settings menu icons (2026-12-03): white-on-transparent shapes, tinted in Roblox with ImageColor3
or drawn in full colour with a dark outline (the icon-pack look: chunky, thick black outline).

Writes next to this script:
  Settings_Gear.png    gold gear with a dark outline (the top-right button)
  Settings_Music.png   note (music row)
  Settings_Sound.png   speaker with waves (sound effects row)
  Settings_Bolt.png    lightning bolt (FPS boost row)
Run: python make_settings_icons.py
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
S = 512          # final size
SS = 4           # supersampling
INK = (14, 12, 32, 255)


def canvas():
    return Image.new("RGBA", (S * SS, S * SS), (0, 0, 0, 0))


def finish(img, name):
    img = img.resize((S, S), Image.LANCZOS)
    img.save(os.path.join(HERE, name))
    print("wrote", name)


def gear_polygon(cx, cy, r_out, r_in, teeth, tooth_frac=0.42, steps=12):
    pts = []
    for i in range(teeth):
        a0 = (i / teeth) * 2 * math.pi
        a1 = ((i + tooth_frac) / teeth) * 2 * math.pi
        a2 = ((i + 0.5) / teeth) * 2 * math.pi
        a3 = ((i + 0.5 + tooth_frac) / teeth) * 2 * math.pi
        # tooth top (slightly narrower than its base)
        for k in range(steps + 1):
            a = a0 + (a1 - a0) * k / steps
            pts.append((cx + r_out * math.cos(a), cy + r_out * math.sin(a)))
        for k in range(steps + 1):
            a = a2 + (a3 - a2) * k / steps
            pts.append((cx + r_in * math.cos(a), cy + r_in * math.sin(a)))
    return pts


def dilate(mask, px):
    """grow a 1-channel mask by about px pixels (repeated 9x9 max filters)"""
    for _ in range(max(1, round(px / 4))):
        mask = mask.filter(ImageFilter.MaxFilter(9))
    return mask


def gear():
    img = canvas()
    d = ImageDraw.Draw(img)
    c = S * SS / 2
    k = SS
    outline = 24 * k
    teeth = 8
    r_out, r_in = 214 * k, 170 * k
    # gold body mask, rotated so a tooth points straight up
    body = Image.new("L", img.size, 0)
    bd = ImageDraw.Draw(body)
    bd.polygon(gear_polygon(c, c, r_out, r_in, teeth, 0.42), fill=255)
    bd.ellipse((c - r_in, c - r_in, c + r_in, c + r_in), fill=255)
    body = body.rotate(90 - 360 / teeth * 0.21, resample=Image.BICUBIC, center=(c, c))
    # even dark outline = the body grown on every side (done at half size: fast)
    small = body.resize((S * 2, S * 2), Image.BILINEAR)
    ring = dilate(small, outline / 2).resize(img.size, Image.BILINEAR)
    img.paste(Image.new("RGBA", img.size, INK), (0, 0), ring)
    grad = Image.new("RGBA", img.size)
    gd = ImageDraw.Draw(grad)
    top, bottom = (255, 232, 120), (240, 150, 20)
    for y in range(img.size[1]):
        t = y / img.size[1]
        col = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)) + (255,)
        gd.line([(0, y), (img.size[0], y)], fill=col)
    img.paste(grad, (0, 0), body)
    # hole
    hole = 74 * k
    d.ellipse((c - hole - outline, c - hole - outline, c + hole + outline, c + hole + outline), fill=INK)
    d.ellipse((c - hole, c - hole, c + hole, c + hole), fill=(0, 0, 0, 0))
    # gloss: soft white arc on the top-left
    gloss = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gl = ImageDraw.Draw(gloss)
    gl.arc((c - r_in + 30 * k, c - r_in + 30 * k, c + r_in - 30 * k, c + r_in - 30 * k), 190, 265, fill=(255, 255, 255, 170), width=26 * k)
    gloss = gloss.filter(ImageFilter.GaussianBlur(5 * k))
    img.alpha_composite(gloss)
    finish(img, "Settings_Gear.png")


def note():
    img = canvas()
    d = ImageDraw.Draw(img)
    k = SS
    w = (255, 255, 255, 255)
    # two heads + stems + beam
    for hx in (150, 350):
        d.ellipse(((hx - 70) * k, 330 * k, (hx + 70) * k, 450 * k), fill=w)
    d.rectangle((192 * k, 110 * k, 222 * k, 390 * k), fill=w)
    d.rectangle((392 * k, 70 * k, 422 * k, 390 * k), fill=w)
    d.polygon([(192 * k, 110 * k), (422 * k, 70 * k), (422 * k, 140 * k), (192 * k, 180 * k)], fill=w)
    finish(img, "Settings_Music.png")


def speaker():
    img = canvas()
    d = ImageDraw.Draw(img)
    k = SS
    w = (255, 255, 255, 255)
    d.rectangle((60 * k, 190 * k, 160 * k, 320 * k), fill=w)
    d.polygon([(150 * k, 190 * k), (280 * k, 90 * k), (280 * k, 420 * k), (150 * k, 320 * k)], fill=w)
    for r in (70, 140):
        d.arc(((300 - r) * k, (255 - r) * k, (300 + r) * k, (255 + r) * k), -50, 50, fill=w, width=34 * k)
    finish(img, "Settings_Sound.png")


def bolt():
    img = canvas()
    d = ImageDraw.Draw(img)
    k = SS
    pts = [(300, 30), (110, 290), (240, 290), (190, 482), (402, 200), (268, 200), (330, 30)]
    d.polygon([(x * k, y * k) for x, y in pts], fill=(255, 255, 255, 255))
    finish(img, "Settings_Bolt.png")


if __name__ == "__main__":
    gear()
    note()
    speaker()
    bolt()
