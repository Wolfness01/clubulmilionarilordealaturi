# Trails v2 (2026-11-12): ONE source for the trail textures, the trail specs and the shop renders.
#   python make_trails.py [--renders]   (needs Pillow + numpy; --renders also redraws the shop renders)
# Writes next to this file:
#   T_Trail2_<Name>.png   512x128 trail textures (X = along the trail, Y = across the width, tile in X)
#   T_TrailFX_<Name>.png  128x128 particle sprites
#   trails_spec.json      every trail's layers + particles (the Studio template builder reads this)
#   <repo>/Renders/Trails/Render_Trail_<Id>.png   512x512 transparent: the same swoosh for every trail, drawn with that
#                                   trail's own textures, colours and particles
import json
import math
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.dirname(os.path.abspath(__file__))
VFX = os.path.join(OUT, "..", "Treadmill_Themes", "VFX")
RENDERS = os.path.join(OUT, "..", "..", "Renders", "Trails")   # all renders live in the top-level Renders folder
W, H, SS = 512, 128, 2          # texture size, supersample
TW, TH = W * SS, H * SS


# ----------------------------------------------------------------------------------------------- helpers
def grid():
    x = np.arange(TW)[None, :].repeat(TH, 0).astype(np.float32)
    y = np.arange(TH)[:, None].repeat(TW, 1).astype(np.float32)
    v = (y + 0.5) / TH * 2 - 1          # -1 .. 1 across the width
    return x, y, v


def to_img(r, g, b, a):
    arr = np.stack([np.broadcast_to(c, (TH, TW)) for c in (r, g, b, a)], -1)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")


def down(img, size):
    """Premultiplied downscale (no dark fringes)."""
    return img.convert("RGBa").resize(size, Image.LANCZOS).convert("RGBA")


def save_tex(img, name):
    """Drawn landscape (X along the trail), saved turned 90 degrees: a Roblox Trail maps the image's X across the
    width (Attachment0 -> Attachment1) and the image's Y along the trail (checked in Studio 2026-11-12)."""
    down(img, (W, H)).transpose(Image.ROTATE_90).save(os.path.join(OUT, "T_Trail2_%s.png" % name))


def tex_soft():
    x, y, v = grid()
    save_tex(to_img(255, 255, 255, 255 * np.clip(1 - np.abs(v), 0, 1) ** 1.6), "Soft")


def edge(v, limit=0.94, soft=0.06):
    """1 inside |v| < limit, anti-aliased fade to 0."""
    return np.clip((limit + soft - np.abs(v)) / soft, 0, 1)


def wave(x, rng, freqs, amp=1.0):
    """Tileable 1D noise (integer frequencies over the tile width), about -amp .. amp."""
    out = np.zeros_like(x)
    for k in freqs:
        out += np.sin(x / TW * math.tau * k + rng.uniform(0, math.tau)) / math.sqrt(len(freqs))
    return out * amp


def wrap_draw(fn):
    """Draws on a transparent layer three times (x - W, x, x + W) so shapes wrap around the tile."""
    layer = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for ox in (-TW, 0, TW):
        fn(d, ox)
    return layer


def star4(d, x, y, r, fill):
    d.polygon([(x, y - r), (x + r * 0.22, y - r * 0.22), (x + r, y), (x + r * 0.22, y + r * 0.22),
               (x, y + r), (x - r * 0.22, y + r * 0.22), (x - r, y), (x - r * 0.22, y - r * 0.22)], fill=fill)


# ----------------------------------------------------------------------------------------------- trail textures
def tex_snow():
    rng = random.Random(11)
    x, y, v = grid()
    a = 225 * np.clip(1 - np.abs(v), 0, 1) ** 0.6
    k = np.clip(np.abs(v), 0, 1) ** 1.5                       # deeper blue toward the edges (reads on white snow)
    img = to_img(165 - 85 * k, 212 - 72 * k, 255 - 15 * k, a)
    dots = []
    for _ in range(70):
        dots.append((rng.uniform(0, TW), TH / 2 + rng.gauss(0, TH * 0.2), rng.uniform(2, 7)))

    def draw(d, ox):
        for px, py, r in dots:
            d.ellipse((px + ox - r, py - r, px + ox + r, py + r), fill=(255, 255, 255, 255))
        for i in range(9):
            px, py = (i + 0.5) * TW / 9, TH / 2 + (rng.random() - 0.5) * TH * 0.5
            star4(d, px + ox, py, 15, (255, 255, 255, 255))
    rng2 = random.Random(5)
    rng = rng2
    layer = wrap_draw(draw).filter(ImageFilter.GaussianBlur(1.2))
    save_tex(Image.alpha_composite(img, layer), "Snow")


def tex_candy():
    x, y, v = grid()
    period = TW / 4
    ph = ((x + y * 0.9) / period) % 1.0
    red = np.clip((0.5 - np.abs(ph - 0.5) - 0.25) * period / 2 + 0.5, 0, 1)   # AA stripes
    r = 255 - red * (255 - 224)
    g = 255 - red * (255 - 22)
    b = 255 - red * (255 - 48)
    gloss = np.exp(-((v + 0.38) / 0.16) ** 2) * 55 - np.clip(v - 0.45, 0, 1) * 70   # top sheen, bottom shade
    rim = np.clip((np.abs(v) - 0.80) / 0.03, 0, 1)                                   # white piping on both edges
    r = r + gloss; g = g + gloss; b = b + gloss
    r = r * (1 - rim) + 255 * rim; g = g * (1 - rim) + 255 * rim; b = b * (1 - rim) + 255 * rim
    save_tex(to_img(r, g, b, 255 * edge(v, 0.92, 0.05)), "Candy")


def tex_ice():
    rng = random.Random(21)
    nrng = np.random.default_rng(21)
    x, y, v = grid()
    pts = [(rng.uniform(0, TW), rng.uniform(0, TH)) for _ in range(46)]
    shades = nrng.uniform(0.0, 1.0, len(pts))
    d1 = np.full((TH, TW), 1e9, np.float32); d2 = np.full((TH, TW), 1e9, np.float32)
    idx = np.zeros((TH, TW), np.int32)
    for i, (px, py) in enumerate(pts):
        dx = np.abs(x - px); dx = np.minimum(dx, TW - dx)
        dist = np.sqrt((dx * 0.55) ** 2 + (y - py) ** 2)      # facets stretched along the trail
        closer = dist < d1
        d2 = np.where(closer, d1, np.minimum(d2, dist))
        idx = np.where(closer, i, idx)
        d1 = np.where(closer, dist, d1)
    s = shades[idx]
    line = np.clip(1 - (d2 - d1) / 5.0, 0, 1)
    r = 55 + 140 * s; g = 135 + 100 * s; b = 235 + 20 * s
    r = r + (255 - r) * line; g = g + (255 - g) * line; b = b + (255 - b) * line
    lim = 0.70 + 0.24 * np.abs(((x / TW * 9) % 1.0) * 2 - 1) + wave(x, rng, (3, 7), 0.04)   # jagged crystal edge
    rim = np.clip(1 - (lim - np.abs(v)) / 0.07, 0, 1)        # dark blue outline along the jagged edge
    r = r * (1 - rim) + 35 * rim; g = g * (1 - rim) + 95 * rim; b = b * (1 - rim) + 210 * rim
    a = np.clip((lim - np.abs(v)) / 0.05, 0, 1) * (215 + 40 * line)
    save_tex(to_img(r, g, b, a), "Ice")


def tex_lights():
    x, y, v = grid()
    img = to_img(255, 225, 150, 46 * np.clip(1 - np.abs(v), 0, 1) ** 0.8)
    cols = [(255, 45, 55), (255, 205, 50), (60, 230, 95), (70, 150, 255)]

    def wire_y(px, row):
        return TH / 2 + row * TH * 0.27 + math.sin(px / TW * math.tau * 2 + row) * TH * 0.07

    def wires(d, ox):
        for row in (-1, 1):
            pts = [(px + ox, wire_y(px, row)) for px in range(0, TW + 1, 8)]
            d.line(pts, fill=(25, 95, 45, 255), width=7)
    glow = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
    bulbs = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
    for ox in (-TW, 0, TW):
        g = ImageDraw.Draw(glow); bd = ImageDraw.Draw(bulbs)
        for row in (-1, 1):
            for i in range(4):
                px = (i + (0.25 if row < 0 else 0.75)) * TW / 4 + ox
                py = wire_y(px - ox, row)
                c = cols[(i + (0 if row < 0 else 2)) % 4]
                g.ellipse((px - 46, py - 46, px + 46, py + 46), fill=c + (190,))
                bd.rectangle((px - 8, py - 9, px + 8, py + 9), fill=(215, 215, 215, 255))
                cy = py - row * 22           # bulbs point inward
                bd.ellipse((px - 17, cy - 22, px + 17, cy + 22), fill=c + (255,))
                bd.ellipse((px - 9, cy - 13, px - 1, cy - 2), fill=(255, 255, 255, 235))
    glow = glow.filter(ImageFilter.GaussianBlur(16))
    img = Image.alpha_composite(img, glow)
    img = Image.alpha_composite(img, wrap_draw(wires))
    save_tex(Image.alpha_composite(img, bulbs), "Lights")


def tex_aurora():
    rng = random.Random(31)
    x, y, v = grid()
    xs = x + 60 * np.sin(v * 2.4)                       # rays lean across the width
    rays = 0.55 + 0.45 * (wave(xs, rng, (5, 9, 14, 23), 1.0))
    rays = np.clip(rays, 0.4, 1.3)
    fine = 0.8 + 0.2 * np.sin(xs / TW * math.tau * 46)
    lim = 0.80 + wave(x, rng, (2, 5), 0.12)
    a = np.clip((lim - np.abs(v)) / 0.45, 0, 1) ** 0.8 * rays * fine * 255
    save_tex(to_img(255, 255, 255, a), "Aurora")


def tex_gold():
    x, y, v = grid()
    av = np.abs(v)
    base = 1 - av ** 2 * 0.42                                # darker toward the edges
    sheen = np.exp(-((v + 0.33) / 0.13) ** 2) * 0.55          # long highlight
    ph = ((x + y * 1.6) / (TW / 2)) % 1.0
    flash = np.exp(-((ph - 0.5) / 0.07) ** 2) * 0.45          # 2 diagonal flashes per tile
    stitch = np.exp(-((av - 0.76) / 0.035) ** 2) * 0.5
    k = base + sheen + flash + stitch
    r = 255 * np.clip(k, 0, 1.25); g = 196 * k + 40 * (sheen + flash); b = 40 * k + 150 * (sheen + flash)
    dark = np.clip((av - 0.88) / 0.03, 0, 1)                  # deep gold border
    r = r * (1 - dark) + 190 * dark; g = g * (1 - dark) + 112 * dark; b = b * (1 - dark) + 8 * dark
    save_tex(to_img(r, g, b, 255 * edge(v, 0.94, 0.04)), "Gold")


def tex_rainbow():
    rng = random.Random(41)
    x, y, v = grid()
    cols = np.array([(255, 60, 80), (255, 150, 40), (255, 232, 70), (70, 235, 110), (70, 170, 255), (175, 95, 255)], np.float32)
    f = np.clip((v + 0.92) / 1.84, 0, 0.9999) * (len(cols) - 1)
    i0 = np.floor(f).astype(int); t = f - i0
    t = np.clip((t - 0.5) / 0.28 + 0.5, 0, 1)                 # mostly solid bands, short blends
    rgb = cols[i0] * (1 - t[..., None]) + cols[np.minimum(i0 + 1, len(cols) - 1)] * t[..., None]
    sh = np.exp(-((v + 0.5) / 0.3) ** 2) * 40
    img = to_img(rgb[..., 0] + sh, rgb[..., 1] + sh, rgb[..., 2] + sh, 250 * edge(v, 0.92, 0.05))
    stars = [(rng.uniform(0, TW), rng.uniform(TH * 0.16, TH * 0.84), rng.uniform(10, 24)) for _ in range(16)]

    def draw(d, ox):
        for px, py, r in stars:
            star4(d, px + ox, py, r, (255, 255, 255, 255))
    save_tex(Image.alpha_composite(img, wrap_draw(draw)), "Rainbow")


def tex_wrap():
    x, y, v = grid()
    av = np.abs(v)
    r = np.full_like(x, 208.0); g = np.full_like(x, 28.0); b = np.full_like(x, 46.0)
    sh = np.exp(-((v + 0.55) / 0.2) ** 2) * 30
    r += sh; g += sh; b += sh
    img = to_img(r, g, b, 255 * edge(v, 0.93, 0.05))

    def draw(d, ox):
        step = TW / 8
        for i in range(8):
            for row, py in enumerate((TH * 0.22, TH * 0.78)):
                px = (i + (0.5 if row else 0.0)) * step + ox
                d.ellipse((px - 11, py - 11, px + 11, py + 11), fill=(255, 255, 255, 255))
        d.rectangle((ox, TH * 0.385, ox + TW, TH * 0.615), fill=(255, 205, 60, 255))        # gold ribbon down the middle
        d.rectangle((ox, TH * 0.385, ox + TW, TH * 0.42), fill=(255, 240, 150, 255))
        d.rectangle((ox, TH * 0.585, ox + TW, TH * 0.615), fill=(200, 135, 20, 255))
        for py in (TH * 0.085, TH * 0.915):                                                  # green piping
            d.rectangle((ox, py - 5, ox + TW, py + 5), fill=(40, 170, 80, 255))
    img = Image.alpha_composite(img, wrap_draw(draw))
    arr = np.array(img).astype(np.float32)
    arr[..., 3] = 255 * edge(v, 0.93, 0.05)
    save_tex(Image.fromarray(arr.astype(np.uint8), "RGBA"), "Wrap")


def tex_wind():
    rng = random.Random(51)
    x, y, v = grid()
    base = 120 * np.clip(1 - np.abs(v), 0, 1) ** 0.7
    a = np.zeros_like(x)
    for _ in range(34):
        cy = rng.uniform(-0.85, 0.85); cx = rng.uniform(0, TW)
        ln = rng.uniform(TW * 0.18, TW * 0.5); th = rng.uniform(0.018, 0.06); amp = rng.uniform(120, 255)
        dx = (x - cx) % TW
        dx = np.where(dx > TW / 2, dx - TW, dx)
        along = np.clip(1 - (dx / (ln / 2)) ** 2, 0, 1)
        cyv = cy + 0.05 * np.sin(x / TW * math.tau * 2 + cx)
        a = np.maximum(a, amp * along * np.exp(-((v - cyv) / th) ** 2))
    a = a * edge(v, 0.9, 0.1)
    m = a / 255                                               # streaks white, haze blue
    save_tex(to_img(105 + 150 * m, 165 + 90 * m, 245 + 10 * m, np.maximum(a, base)), "Wind")


def tex_flame():
    rng = random.Random(61)
    x, y, v = grid()
    tooth = np.abs(((x / TW * 7 + 0.3 * np.sin(x / TW * math.tau * 3)) % 1.0) * 2 - 1)   # 7 flame tongues per tile
    lim = 0.50 + 0.45 * tooth ** 1.3 + wave(x, rng, (4, 11), 0.04)
    body = np.clip((lim - np.abs(v)) / 0.10, 0, 1)
    core = np.clip((lim * 0.55 - np.abs(v)) / 0.2, 0, 1)
    lick = 0.72 + 0.28 * wave(x + 90 * v, rng, (6, 13, 19), 1.0)
    a = body * (205 + 50 * core) * np.clip(lick, 0.62, 1)
    save_tex(to_img(255, 255, 255, a), "Flame")


# ----------------------------------------------------------------------------------------------- particle sprites
def fx_present():
    S = 256
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    line = (95, 10, 25, 255)
    d.rounded_rectangle((36, 104, 220, 236), 10, fill=(214, 32, 50, 255), outline=line, width=6)       # box
    d.rectangle((40, 104, 216, 128), fill=(165, 18, 36, 255))                                           # lid shadow
    d.rounded_rectangle((24, 70, 232, 112), 10, fill=(236, 50, 66, 255), outline=line, width=6)         # lid
    d.rectangle((108, 72, 148, 234), fill=(255, 208, 60, 255))                                          # ribbon
    d.rectangle((108, 72, 120, 234), fill=(255, 238, 150, 255))
    for sx in (-1, 1):                                                                                  # bow
        cx = 128 + sx * 36
        d.ellipse((cx - 34, 22, cx + 34, 76), fill=(255, 208, 60, 255), outline=(170, 110, 10, 255), width=6)
        d.ellipse((cx - 14, 38, cx + 14, 62), fill=(214, 150, 20, 255))
    d.ellipse((110, 44, 146, 80), fill=(255, 225, 100, 255), outline=(170, 110, 10, 255), width=5)
    for px, py in ((66, 150), (184, 150), (66, 204), (184, 204)):                                       # dots
        d.ellipse((px - 9, py - 9, px + 9, py + 9), fill=(255, 255, 255, 255))
    down(img, (128, 128)).save(os.path.join(OUT, "T_TrailFX_Present.png"))


def fx_shard():
    S = 256
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    top, right, bot, left, mid = (128, 10), (182, 118), (128, 246), (74, 118), (128, 118)
    d.polygon([top, right, mid], fill=(215, 215, 215, 255))
    d.polygon([top, left, mid], fill=(255, 255, 255, 255))
    d.polygon([bot, right, mid], fill=(165, 165, 165, 255))
    d.polygon([bot, left, mid], fill=(225, 225, 225, 255))
    d.line([top, right, bot, left, top], fill=(255, 255, 255, 255), width=5)
    a = img.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda p: int(p * 0.7))
    g = Image.new("RGBA", (S, S), (255, 255, 255, 0)); g.putalpha(a)
    down(Image.alpha_composite(g, img), (128, 128)).save(os.path.join(OUT, "T_TrailFX_Shard.png"))


def fx_confetti():
    S = 256
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((58, 28, 198, 228), 22, fill=(255, 255, 255, 255))
    d.rounded_rectangle((128, 28, 198, 228), 22, fill=(205, 205, 205, 255))
    d.rectangle((120, 28, 150, 228), fill=(232, 232, 232, 255))
    down(img, (128, 128)).save(os.path.join(OUT, "T_TrailFX_Confetti.png"))


# ----------------------------------------------------------------------------------------------- trail specs
# Sequences: [(time, value)], time 0 = at the rider, 1 = the old end of the trail.
# Layer: Tex (T_Trail2_<Tex>.png, or "Soft" = the old soft band), Mode Static/Wrap/Stretch, TexLength (studs per tile),
#   Width (studs across; scaled per equipment), Length (studs long at any speed), Plane "Flat" (on the ground behind the
#   gear) or "Up" (a standing band from Y0 to Y1 above the ground, so the trail also reads from the side), Lift (studs
#   above the anchor for Flat), LE = LightEmission, Render = drawn in the shop render.
# Particle: Sprite (file in this folder / the VFX folder, used by the render) + Tex (key resolved in Studio).
WHITE = (255, 255, 255)
RAINBOW = [(0, (255, 70, 90)), (0.2, (255, 160, 50)), (0.4, (255, 235, 80)), (0.6, (80, 255, 120)), (0.8, (80, 170, 255)), (1, (190, 100, 255))]
POP = [(0, 0), (0.2, 1), (0.7, 1), (1, 0)]          # particle size shape (x Size)
FADE = [(0, 0), (0.7, 0), (1, 1)]                   # particle transparency


def P(name, tex, rate, size, life=(0.7, 1.1), speed=(1, 3), color=WHITE, shape=POP, transp=FADE, accel=(0, 0, 0),
      spread=60, rot=(0, 360), rotspeed=(-90, 90), le=0.5, bright=1.0, drag=1.0, emit="Top", z=0):
    return dict(Name=name, Tex=tex, Rate=rate, Size=size, Life=life, Speed=speed,
                Color=color if isinstance(color, list) else [(0, color), (1, color)], Shape=shape, Transp=transp,
                Accel=accel, Spread=spread, Rot=rot, RotSpeed=rotspeed, LE=le, Bright=bright, Drag=drag, Emit=emit, Z=z)


def L(name, tex, width, length, color, transp, ws, mode="Static", texlength=6.0, plane="Flat", lift=0.0, y0=0.1, y1=2.4,
      le=0.5, bright=1.0, render=True):
    return dict(Name=name, Tex=tex, Width=width, Length=length, Color=color if isinstance(color, list) else [(0, color), (1, color)],
                Transp=transp, WidthScale=ws, Mode=mode, TexLength=texlength, Plane=plane, Lift=lift, Y0=y0, Y1=y1,
                LE=le, Bright=bright, Render=render and plane == "Flat")


TRAILS = {
    "SnowDust": dict(
        Layers=[L("Main", "Snow", 2.6, 13, [(0, (185, 220, 255)), (1, (110, 165, 255))], [(0, 0.05), (0.6, 0.4), (1, 1)], [(0, 1), (1, 0.55)], le=0.6, bright=1.4)],
        Particles=[P("Flakes", "Snowflake", 14, 0.7, speed=(1, 3), le=0.6),
                   P("Puffs", "SoftDot", 9, 1.3, life=(0.6, 0.9), speed=(0.5, 2), shape=[(0, 0.4), (1, 1)], transp=[(0, 0.45), (1, 1)], le=0.3),
                   P("Twinkles", "Twinkle", 7, 0.6, life=(0.5, 0.8), le=1, bright=2)]),
    "CandyCane": dict(
        Layers=[L("Main", "Candy", 2.3, 14, WHITE, [(0, 0), (0.75, 0.12), (1, 1)], [(0, 1), (1, 0.7)], texlength=5, le=0.15)],
        Particles=[P("Peppermints", "Swirl", 7, 0.8, speed=(3, 6), color=(255, 70, 90), accel=(0, -14, 0), spread=40, rotspeed=(-240, 240), le=0.2),
                   P("Candies", "Candy", 5, 0.75, speed=(3, 6), color=[(0, (255, 150, 190)), (1, (255, 255, 255))], accel=(0, -14, 0), spread=40, le=0.2),
                   P("Sparkles", "Twinkle", 9, 0.6, life=(0.5, 0.8), le=1, bright=2)]),
    "FrostBite": dict(
        Layers=[L("Main", "Ice", 2.7, 14, [(0, WHITE), (1, (150, 215, 255))], [(0, 0), (0.7, 0.25), (1, 1)], [(0, 1), (1, 0.5)], le=0.6, bright=1.3)],
        Particles=[P("Shards", "Shard", 12, 0.75, speed=(3, 7), color=[(0, WHITE), (1, (120, 210, 255))], accel=(0, -10, 0), spread=45, rotspeed=(-200, 200), le=0.8, bright=1.5),
                   P("Flakes", "Snowflake", 8, 0.6, color=(200, 235, 255), le=0.6),
                   P("Mist", "SoftDot", 7, 1.8, life=(0.7, 1.0), speed=(0.5, 1.5), color=(175, 222, 255), shape=[(0, 0.4), (1, 1)], transp=[(0, 0.55), (1, 1)], le=0.4)]),
    "ChristmasLights": dict(
        Layers=[L("Main", "Lights", 2.6, 16, WHITE, [(0, 0), (0.8, 0.1), (1, 1)], [(0, 1), (1, 0.9)], le=0.8, bright=1.6)],
        Particles=[P("Red", "SoftDot", 4, 0.9, color=(255, 55, 65), le=1, bright=2.2),
                   P("Gold", "SoftDot", 4, 0.9, color=(255, 210, 60), le=1, bright=2.2),
                   P("Green", "SoftDot", 4, 0.9, color=(70, 240, 105), le=1, bright=2.2),
                   P("Blue", "SoftDot", 4, 0.9, color=(80, 160, 255), le=1, bright=2.2),
                   P("Twinkles", "Twinkle", 8, 0.6, life=(0.5, 0.8), color=(255, 235, 170), le=1, bright=2)]),
    "Aurora": dict(
        Layers=[L("Main", "Aurora", 3.4, 18, [(0, (30, 235, 140)), (0.33, (40, 200, 255)), (0.67, (90, 110, 255)), (1, (180, 80, 255))],
                  [(0, 0.05), (0.5, 0.3), (1, 1)], [(0, 0.9), (0.4, 1.2), (1, 0.9)], mode="Wrap", texlength=8, le=1, bright=1.8),
                L("Core", "Soft", 1.0, 9, (215, 255, 240), [(0, 0.2), (1, 1)], [(0, 1), (1, 0.6)], mode="Stretch", lift=0.05, le=1, bright=1.5),
                L("Curtain", "Aurora", 0, 15, [(0, (30, 235, 140)), (0.5, (40, 180, 255)), (1, (180, 80, 255))],
                  [(0, 0.3), (0.5, 0.5), (1, 1)], [(0, 1), (1, 1.2)], mode="Wrap", texlength=8, plane="Up", y1=2.8, le=1, bright=1.5)],
        Particles=[P("Wisps", "SoftDot", 9, 1.4, life=(0.8, 1.2), speed=(0.5, 2), color=[(0, (90, 255, 180)), (1, (190, 120, 255))], accel=(0, 3, 0), transp=[(0, 0.35), (1, 1)], le=1, bright=1.6),
                   P("Twinkles", "Twinkle", 11, 0.7, color=(200, 255, 230), accel=(0, 2, 0), le=1, bright=2)]),
    "GoldenRibbon": dict(
        Layers=[L("Main", "Gold", 2.2, 16, WHITE, [(0, 0), (0.8, 0.05), (1, 1)], [(0, 1), (1, 0.75)], le=0.3, bright=1.3)],
        Particles=[P("Coins", "Coin", 7, 0.8, life=(0.8, 1.1), speed=(5, 8), color=(255, 215, 70), accel=(0, -22, 0), spread=35, rotspeed=(-300, 300), le=0.3,
                     shape=[(0, 0.5), (0.15, 1), (0.85, 1), (1, 0)]),
                   P("Glints", "Twinkle", 11, 0.75, life=(0.5, 0.8), color=(255, 235, 150), le=1, bright=2.2)]),
    "Starfall": dict(
        Layers=[L("Main", "Rainbow", 2.8, 18, WHITE, [(0, 0), (0.7, 0.18), (1, 1)], [(0, 1), (1, 0.5)], texlength=8, le=0.7, bright=1.5),
                L("Core", "Soft", 0.8, 8, WHITE, [(0, 0.2), (1, 1)], [(0, 1), (1, 0.5)], mode="Stretch", lift=0.05, le=1, bright=1.5),
                L("Glow", "Soft", 0, 12, RAINBOW, [(0, 0.45), (1, 1)], [(0, 1), (1, 0.8)], mode="Stretch", plane="Up", y1=2.2, le=1, bright=1.4)],
        Particles=[P("StarsGold", "Star", 5, 0.9, speed=(2, 5), color=(255, 232, 90), le=1, bright=1.8),
                   P("StarsPink", "Star", 5, 0.9, speed=(2, 5), color=(255, 110, 190), le=1, bright=1.8),
                   P("StarsBlue", "Star", 5, 0.9, speed=(2, 5), color=(100, 200, 255), le=1, bright=1.8),
                   P("Twinkles", "Twinkle", 11, 0.7, life=(0.5, 0.8), le=1, bright=2.2)]),
    "AdventStar": dict(      # Daily Rewards: first full week (2026-11-16), not sold
        Layers=[L("Main", "Gold", 2.7, 18, WHITE, [(0, 0), (0.75, 0.12), (1, 1)], [(0, 1), (1, 0.55)], texlength=7, le=0.4, bright=1.3),
                L("Core", "Soft", 0.9, 9, (255, 245, 210), [(0, 0.15), (1, 1)], [(0, 1), (1, 0.5)], mode="Stretch", lift=0.05, le=1, bright=1.5),
                L("Glow", "Soft", 0, 12, [(0, (255, 60, 70)), (0.5, (255, 210, 70)), (1, (60, 220, 110))], [(0, 0.4), (1, 1)], [(0, 1), (1, 0.8)], mode="Stretch", plane="Up", y1=2.3, le=1, bright=1.4)],
        Particles=[P("StarsGold", "Star", 7, 1.05, speed=(2, 5), color=(255, 215, 60), rotspeed=(-120, 120), le=1, bright=1.8),
                   P("StarsRed", "Star", 4, 0.8, speed=(2, 5), color=(255, 70, 80), rotspeed=(-120, 120), le=1, bright=1.8),
                   P("StarsGreen", "Star", 4, 0.8, speed=(2, 5), color=(70, 230, 110), rotspeed=(-120, 120), le=1, bright=1.8),
                   P("Twinkles", "Twinkle", 11, 0.7, life=(0.5, 0.8), color=(255, 235, 150), le=1, bright=2.2)]),
    "PresentParade": dict(
        Layers=[L("Main", "Wrap", 2.4, 14, WHITE, [(0, 0), (0.75, 0.1), (1, 1)], [(0, 1), (1, 0.7)], le=0.2)],
        Particles=[P("Presents", "Present", 6, 1.05, life=(0.8, 1.1), speed=(6, 9), accel=(0, -24, 0), spread=35, rot=(-25, 25), rotspeed=(-160, 160), le=0,
                     shape=[(0, 0.3), (0.15, 1), (0.85, 1), (1, 0)], transp=[(0, 0), (0.9, 0), (1, 1)]),
                   P("ConfettiRed", "Confetti", 6, 0.34, speed=(5, 9), color=(255, 70, 85), accel=(0, -14, 0), spread=50, rotspeed=(-400, 400), le=0.2),
                   P("ConfettiGold", "Confetti", 6, 0.34, speed=(5, 9), color=(255, 215, 70), accel=(0, -14, 0), spread=50, rotspeed=(-400, 400), le=0.2),
                   P("ConfettiGreen", "Confetti", 6, 0.34, speed=(5, 9), color=(70, 225, 110), accel=(0, -14, 0), spread=50, rotspeed=(-400, 400), le=0.2)]),
    # Blizzard v2 (issue 69, 2026-11-16): looked like Snow Dust (same pale blue, same flakes, fewer of them). Now a
    # storm: deep blue -> violet wind ribbon with a white core, dark blue haze, a wall of big flakes + ice shards.
    "Blizzard": dict(
        Layers=[L("Main", "Wind", 3.8, 20, [(0, (235, 248, 255)), (0.35, (90, 170, 255)), (1, (80, 70, 230))], [(0, 0), (0.6, 0.3), (1, 1)], [(0, 0.8), (0.5, 1.2), (1, 1.5)], mode="Wrap", texlength=9, le=0.7, bright=1.6),
                L("Mist", "Soft", 3.4, 15, (60, 100, 230), [(0, 0.35), (1, 1)], [(0, 1), (1, 1.3)], mode="Stretch", lift=-0.05, le=0.4),
                L("Gale", "Wind", 0, 16, [(0, (170, 225, 255)), (1, (90, 80, 235))], [(0, 0.15), (0.6, 0.4), (1, 1)], [(0, 0.8), (1, 1.3)], mode="Wrap", texlength=9, plane="Up", y1=3.2, le=0.7, bright=1.4)],
        Particles=[P("Flakes", "Snowflake", 45, 1.0, speed=(4, 10), color=[(0, (170, 215, 255)), (1, (110, 140, 255))], spread=80, rotspeed=(-260, 260), le=0.6, bright=1.4),
                   P("Shards", "Shard", 14, 0.8, speed=(4, 9), color=[(0, (200, 240, 255)), (1, (90, 150, 255))], accel=(0, -8, 0), spread=60, rotspeed=(-220, 220), le=0.8, bright=1.5),
                   P("Frost", "Twinkle", 9, 0.65, life=(0.5, 0.8), color=(150, 220, 255), le=1, bright=2),
                   P("Gusts", "SoftDot", 10, 2.8, life=(0.7, 1.0), speed=(1, 3), color=(110, 150, 255), shape=[(0, 0.4), (1, 1)], transp=[(0, 0.55), (1, 1)], le=0.3)]),
    "Frostfire": dict(
        Layers=[L("Main", "Flame", 3.0, 15, [(0, (90, 190, 255)), (0.45, (40, 120, 255)), (1, (30, 70, 220))], [(0, 0), (0.7, 0.2), (1, 1)], [(0, 1), (1, 0.5)], mode="Wrap", texlength=6, le=1, bright=2),
                L("Inner", "Flame", 1.5, 9, [(0, (255, 240, 170)), (0.5, (255, 150, 40)), (1, (255, 60, 20))], [(0, 0), (0.6, 0.2), (1, 1)], [(0, 1), (1, 0.3)], mode="Wrap", texlength=5, lift=0.06, le=1, bright=2),
                L("Blaze", "Flame", 0, 12, [(0, (120, 210, 255)), (0.5, (50, 140, 255)), (1, (30, 70, 220))], [(0, 0.2), (0.6, 0.45), (1, 1)], [(0, 1), (1, 0.4)], mode="Wrap", texlength=6, plane="Up", y1=2.5, le=1, bright=1.8)],
        Particles=[P("BlueFire", "Fire", 22, 1.5, life=(0.4, 0.7), speed=(1, 3), color=[(0, (190, 245, 255)), (1, (40, 110, 255))], shape=[(0, 1), (1, 0.15)], accel=(0, 5, 0), transp=[(0, 0.1), (1, 1)], le=1, bright=2),
                   P("Embers", "Sparks", 14, 0.4, life=(0.6, 1.0), speed=(4, 8), color=[(0, (255, 220, 120)), (1, (255, 90, 20))], accel=(0, 6, 0), spread=70, le=1, bright=2.5),
                   P("IceFlakes", "Snowflake", 6, 0.6, color=(140, 230, 255), le=0.8, bright=1.5)]),
}

# The map is white snow: additive glow (LightEmission / Brightness) turns a trail into a white smear and white
# particles vanish on the ground (seen in Studio 2026-11-12). So glow is capped and white particles get a tint.
GLOW = ("Aurora", "Flame", "Lights", "Soft")       # only matters for the render (soft halo); in Studio every layer is LE 0
WHITE_TINT = {"SnowDust": (90, 165, 255), "CandyCane": (255, 120, 150), "Starfall": (255, 235, 130), "Blizzard": (100, 170, 255)}
for _tid, _t in TRAILS.items():
    for _l in _t["Layers"]:
        _l["Glow"] = _l["Tex"] in GLOW
        _l["LE"] = 0
        _l["Bright"] = 1.0
    for _p in _t["Particles"]:
        _p["Glow"] = _p["LE"] >= 0.8
        _p["LE"] = min(_p["LE"], 0.3)
        _p["Bright"] = min(_p["Bright"], 1.2)
        if _p["Tex"] != "Present" and all(tuple(c[1]) == WHITE for c in _p["Color"]):
            _c = WHITE_TINT.get(_tid, (110, 180, 255))
            _p["Color"] = [(0, _c), (1, _c)]

ORDER = ["SnowDust", "CandyCane", "FrostBite", "ChristmasLights", "Aurora", "GoldenRibbon", "Starfall", "PresentParade", "Blizzard", "Frostfire", "AdventStar"]

SPRITES = {      # particle Tex key -> local PNG for the render
    "Snowflake": os.path.join(VFX, "T_VFX_Snowflake.png"), "Twinkle": os.path.join(VFX, "T_VFX_Twinkle.png"),
    "Star": os.path.join(VFX, "T_VFX_Star.png"), "Swirl": os.path.join(VFX, "T_VFX_Swirl.png"),
    "Candy": os.path.join(VFX, "T_VFX_Candy.png"), "Coin": os.path.join(VFX, "T_VFX_Coin.png"),
    "SoftDot": os.path.join(VFX, "T_VFX_Soft.png"), "Fire": os.path.join(VFX, "T_VFX_Soft.png"),
    "Sparks": os.path.join(VFX, "T_VFX_Twinkle.png"),
    "Present": os.path.join(OUT, "T_TrailFX_Present.png"), "Shard": os.path.join(OUT, "T_TrailFX_Shard.png"),
    "Confetti": os.path.join(OUT, "T_TrailFX_Confetti.png"),
}


# ----------------------------------------------------------------------------------------------- shop renders
RS = 1024                      # render at 1024, saved at 512
MAIN_PX = 300                  # the widest flat layer is always this many pixels wide
CURVE = [(70, 780), (400, 1050), (540, 270), (880, 340)]     # tail (bottom-left) -> rider end (top-right)


def seq_eval(seq, t):
    """seq = [(time, value)], t = numpy array 0..1 -> values (scalars or rgb)."""
    times = np.array([k[0] for k in seq], np.float32)
    vals = np.array([k[1] for k in seq], np.float32)
    if vals.ndim == 1:
        return np.interp(t, times, vals)
    return np.stack([np.interp(t, times, vals[:, c]) for c in range(vals.shape[1])], -1)


def curve_points(n=5200):
    tt = np.linspace(0, 1, 6000)[:, None]
    p = [np.array(c, np.float32) for c in CURVE]
    pts = (1 - tt) ** 3 * p[0] + 3 * (1 - tt) ** 2 * tt * p[1] + 3 * (1 - tt) * tt ** 2 * p[2] + tt ** 3 * p[3]
    seg = np.sqrt(((pts[1:] - pts[:-1]) ** 2).sum(1))
    cum = np.concatenate([[0], np.cumsum(seg)])
    d = np.linspace(0, cum[-1], n)
    xs = np.interp(d, cum, pts[:, 0]); ys = np.interp(d, cum, pts[:, 1])
    tx = np.gradient(xs); ty = np.gradient(ys)
    ln = np.sqrt(tx ** 2 + ty ** 2)
    return xs, ys, -ty / ln, tx / ln, d, cum[-1]


def load_tex(name):
    path = os.path.join(OUT, "T_Trail2_%s.png" % name)
    return np.array(Image.open(path).convert("RGBA").transpose(Image.ROTATE_270)).astype(np.float32)


def render_layer(layer, max_width, geo):
    xs, ys, nx, ny, d, total = geo
    px_per_stud = MAIN_PX / max_width
    s = 1 - d / total                                   # 0 at the rider, 1 at the tail
    tex = load_tex(layer["Tex"])
    th, tw = tex.shape[:2]
    m = 760
    v = np.linspace(-1, 1, m)[None, :]
    half = (layer["Width"] * px_per_stud / 2 * seq_eval(layer["WidthScale"], s))[:, None]
    X = np.rint(xs[:, None] + nx[:, None] * v * half).astype(int)
    Y = np.rint(ys[:, None] + ny[:, None] * v * half).astype(int)
    if layer["Mode"] == "Stretch":
        u = s
    else:
        u = ((total - d) / px_per_stud / layer["TexLength"]) % 1.0
    ui = np.minimum((u * tw).astype(int), tw - 1)[:, None].repeat(m, 1)
    vi = np.minimum(((v + 1) / 2 * th).astype(int), th - 1).repeat(len(s), 0)
    col = tex[vi, ui]
    tint = seq_eval(layer["Color"], s)[:, None, :] / 255
    lift = 1.12 if layer["Glow"] else 1.0             # glowing layers read a little brighter
    col[..., :3] = np.clip(col[..., :3] * tint * lift, 0, 255)
    col[..., 3] *= (1 - seq_eval(layer["Transp"], s))[:, None]
    ok = (X >= 0) & (X < RS) & (Y >= 0) & (Y < RS)
    canvas = np.zeros((RS, RS, 4), np.float32)
    canvas[Y[ok], X[ok]] = col[ok]
    img = Image.fromarray(canvas.astype(np.uint8), "RGBA")
    if layer["Glow"]:                              # glow under emissive layers
        g = img.filter(ImageFilter.GaussianBlur(20))
        ga = g.split()[3].point(lambda p: int(p * 0.55))
        g.putalpha(ga)
        img = Image.alpha_composite(g, img)
    return img


def particle_slots(geo):
    """The same particle positions for every render: along the swoosh, more of them near the rider end."""
    xs, ys, nx, ny, d, total = geo
    rng = random.Random(2026)
    slots = []
    for i in range(22):
        f = 1 - (i / 21) ** 1.5 * 0.86                  # fraction along the curve (1 = rider end)
        k = min(int(f * (len(xs) - 1)), len(xs) - 1)
        side = (1 if i % 2 == 0 else -1) * rng.uniform(0.35, 1.5)
        off = side * MAIN_PX / 2 * 0.9
        slots.append((xs[k] + nx[k] * off + rng.uniform(-18, 18), ys[k] + ny[k] * off + rng.uniform(-18, 18),
                      rng.uniform(0.75, 1.2), rng.uniform(0, 360), rng.random(), 0.45 + 0.55 * f))
    return slots


def render_trail(tid, spec, geo, slots):
    flat = [l for l in spec["Layers"] if l["Render"]]
    max_width = max(l["Width"] for l in flat)
    px_per_stud = MAIN_PX / max_width
    img = Image.new("RGBA", (RS, RS), (0, 0, 0, 0))
    for layer in sorted(flat, key=lambda l: l["Lift"]):
        img = Image.alpha_composite(img, render_layer(layer, max_width, geo))
    parts = spec["Particles"]
    pool = []
    for p in parts:                                      # bigger share of the slots for busier emitters
        pool += [p] * max(1, round(p["Rate"] / 4))
    rng = random.Random(7)
    rng.shuffle(pool)
    for i, (x, y, scale, rot, life, vis) in enumerate(slots):
        p = pool[i % len(pool)]
        sprite = Image.open(SPRITES[p["Tex"]]).convert("RGBA")
        size = max(26, int(p["Size"] * px_per_stud * 1.25 * scale))
        if p["Tex"] in ("Present", "Coin"):
            rot = (rot % 50) - 25
        sprite = sprite.resize((size, size), Image.LANCZOS).rotate(rot, Image.BICUBIC, expand=True)
        arr = np.array(sprite).astype(np.float32)
        tint = seq_eval(p["Color"], np.array([life * 0.6]))[0] / 255
        arr[..., :3] = np.clip(arr[..., :3] * tint, 0, 255)
        soft = p["Transp"][0][1]                         # mist/puff emitters start see-through
        arr[..., 3] *= vis * (1 - soft * 0.8)
        sprite = Image.fromarray(arr.astype(np.uint8), "RGBA")
        if p["Glow"]:
            g = sprite.filter(ImageFilter.GaussianBlur(7))
            sprite = Image.alpha_composite(g, sprite)
        img.alpha_composite(sprite, (int(x - sprite.width / 2), int(y - sprite.height / 2))) if (
            0 <= x - sprite.width / 2 and x + sprite.width / 2 < RS and 0 <= y - sprite.height / 2 and y + sprite.height / 2 < RS) else None
    sh = img.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda p: int(p * 0.4))   # soft shadow: reads on light cards
    shadow = Image.new("RGBA", (RS, RS), (20, 40, 95, 0))
    shadow.putalpha(sh)
    base = Image.new("RGBA", (RS, RS), (0, 0, 0, 0))
    base.alpha_composite(shadow, (0, 10))
    img = Image.alpha_composite(base, img)
    os.makedirs(RENDERS, exist_ok=True)
    down(img, (512, 512)).save(os.path.join(RENDERS, "Render_Trail_%s.png" % tid))


if __name__ == "__main__":
    for fn in (tex_soft, tex_snow, tex_candy, tex_ice, tex_lights, tex_aurora, tex_gold, tex_rainbow, tex_wrap, tex_wind, tex_flame,
               fx_present, fx_shard, fx_confetti):
        fn()
    with open(os.path.join(OUT, "trails_spec.json"), "w") as f:
        json.dump({"Order": ORDER, "Trails": TRAILS}, f, indent=1)
    if "--renders" in sys.argv:          # the uploaded shop renders: only redraw (and re-upload) on purpose
        geo = curve_points()
        slots = particle_slots(geo)
        for tid in ORDER:
            render_trail(tid, TRAILS[tid], geo, slots)
    print("done")
