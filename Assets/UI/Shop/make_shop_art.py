"""Robux shop v3 art (2026-11-15).

Draws the effect textures (rays, 9-slice glow, sparkle) and composes the item
pictures from the Free Icon Pack (cash / shoe piles, chests, pass icons).
Run:  python Assets/UI/Shop/make_shop_art.py   (writes PNGs next to this file)
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PACK = os.path.join(ROOT, "Packs", "Free Icon Pack 3.0.1 (Basic)")


def icon(rel):
    return Image.open(os.path.join(PACK, rel)).convert("RGBA")


def save(img, name):
    img.save(os.path.join(HERE, name))
    print("wrote", name)


# ---------------------------------------------------------------- effects
def rays(n=16, size=512, ss=4):
    S = size * ss
    img = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(img)
    c = S / 2
    for i in range(n):
        a = (i / n) * 2 * math.pi
        w = math.pi / n * 0.55
        pts = [(c, c)]
        for t in (a - w, a + w):
            pts.append((c + math.cos(t) * S, c + math.sin(t) * S))
        d.polygon(pts, fill=255)
    img = img.resize((size, size), Image.LANCZOS)
    # fade out with distance from the centre (and a soft hole in the middle)
    mask = Image.new("L", (size, size), 0)
    px = mask.load()
    for y in range(size):
        for x in range(size):
            r = math.hypot(x - size / 2, y - size / 2) / (size / 2)
            v = max(0.0, 1 - r) ** 1.6 * min(1.0, r / 0.12)
            px[x, y] = int(255 * v)
    alpha = Image.composite(img, Image.new("L", (size, size), 0), mask)
    alpha = Image.eval(alpha, lambda v: v)
    from PIL import ImageChops
    alpha = ImageChops.multiply(img, mask)
    out = Image.new("RGBA", (size, size), (255, 255, 255, 0))
    out.putalpha(alpha)
    return out


def glow9(size=128, inset=40, radius=22, blur=14):
    img = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([inset, inset, size - inset, size - inset], radius=radius, fill=255)
    img = img.filter(ImageFilter.GaussianBlur(blur))
    out = Image.new("RGBA", (size, size), (255, 255, 255, 0))
    out.putalpha(img)
    return out


def glow_ring(size=128, inset=40, radius=22, blur=13):
    """Hollow 9-slice glow for the panel: only the outside halo, the middle stays clear."""
    from PIL import ImageChops
    outer = Image.new("L", (size, size), 0)
    ImageDraw.Draw(outer).rounded_rectangle([inset, inset, size - inset, size - inset], radius=radius, fill=255)
    outer = outer.filter(ImageFilter.GaussianBlur(blur))
    hole = Image.new("L", (size, size), 0)
    ImageDraw.Draw(hole).rounded_rectangle([inset + 3, inset + 3, size - inset - 3, size - inset - 3], radius=radius - 3, fill=255)
    out = Image.new("RGBA", (size, size), (255, 255, 255, 0))
    out.putalpha(ImageChops.subtract(outer, hole))
    return out


def sparkle(size=128):
    S = size * 4
    img = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(img)
    c = S / 2
    for ang in (0, math.pi / 2):
        for sgn in (1, -1):
            pts = []
            for t in (-1, 0, 1):
                pass
    # four-point star: two thin diamonds
    def diamond(lx, ly):
        return [(c - lx, c), (c, c - ly), (c + lx, c), (c, c + ly)]
    d.polygon(diamond(S * 0.07, S * 0.48), fill=255)
    d.polygon(diamond(S * 0.48, S * 0.07), fill=255)
    img = img.resize((size, size), Image.LANCZOS)
    halo = img.filter(ImageFilter.GaussianBlur(6))
    from PIL import ImageChops
    a = ImageChops.lighter(img, Image.eval(halo, lambda v: int(v * 0.8)))
    dot = Image.new("L", (size, size), 0)
    ImageDraw.Draw(dot).ellipse([size * 0.38, size * 0.38, size * 0.62, size * 0.62], fill=255)
    dot = dot.filter(ImageFilter.GaussianBlur(5))
    a = ImageChops.lighter(a, dot)
    out = Image.new("RGBA", (size, size), (255, 255, 255, 0))
    out.putalpha(a)
    return out


# ---------------------------------------------------------------- piles
def compose(parts, size=512, shadow=True):
    """parts = [(icon, cx, cy, s, rot)] in 0..1 units of the canvas, drawn in order."""
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("L", (size, size), 0)
        xs = [p[1] for p in parts]
        ys = [p[2] + p[3] * 0.42 for p in parts]
        left = (min(xs) - 0.2) * size
        right = (max(xs) + 0.2) * size
        bottom = max(ys) * size
        ImageDraw.Draw(sh).ellipse([left, bottom - size * 0.05, right, bottom + size * 0.05], fill=120)
        sh = sh.filter(ImageFilter.GaussianBlur(14))
        dark = Image.new("RGBA", (size, size), (10, 10, 25, 0))
        dark.putalpha(sh)
        canvas.alpha_composite(dark)
    # draw on a bigger canvas so nothing is cut, then fit the whole pile back into `size` with padding
    pad = size // 4
    big = Image.new("RGBA", (size + pad * 2, size + pad * 2), (0, 0, 0, 0))
    big.alpha_composite(canvas, (pad, pad))
    for im, cx, cy, s, rot in parts:
        px = int(size * s)
        t = im.resize((px, px), Image.LANCZOS)
        if rot:
            t = t.rotate(rot, resample=Image.BICUBIC, expand=True)
        big.alpha_composite(t, (int(pad + cx * size - t.width / 2), int(pad + cy * size - t.height / 2)))
    bbox = big.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    crop = big.crop(bbox)
    fit = size * 0.92 / max(crop.width, crop.height)
    crop = crop.resize((max(1, int(crop.width * fit)), max(1, int(crop.height * fit))), Image.LANCZOS)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.alpha_composite(crop, ((size - crop.width) // 2, (size - crop.height) // 2))
    return out


def main():
    save(rays(), "T_Shop_Rays.png")
    save(glow9(), "T_Shop_Glow9.png")
    save(glow_ring(), "T_Shop_GlowRing.png")
    save(sparkle(), "T_Shop_Sparkle.png")

    cash = icon(r"Currency\Cash\256px\Green Cash 1st Outline 256px.png")
    gold = icon(r"Currency\Cash\256px\Golden Cash 1st Outline 256px.png")
    chest = icon(r"Item\Chest\256px\Chest 1st Outline 256px.png")
    shoe = icon(r"Item\Shoe\256px\Blue Shoe 1st Outline 256px.png")
    box = icon(r"Item\Box\256px\Golden Box 1st Outline 256px.png")
    bolt = icon(r"Main\Lighting\256px\Lighting 1st Outline 256px.png")
    magnet = icon(r"Item\Magnet\256px\Golden Magnet 1st Outline 256px.png")
    clover = icon(r"Nature\Clover\256px\Clover 1st Outline 256px.png")
    planet = icon(r"Nature\Planet\256px\Green Planet 1st Outline 256px.png")
    vip = icon(r"Exclusive\VIP\256px\VIP 1st Outline 256px.png")
    crown = icon(r"Item\Crown\256px\Crown 1st Outline 256px.png")

    # cash tiers: one stack -> small pile -> big pile -> chest of cash -> golden chest overflowing
    save(compose([(cash, 0.5, 0.55, 0.78, 0)]), "Shop_Cash1.png")
    save(compose([(cash, 0.36, 0.62, 0.58, 8), (cash, 0.64, 0.62, 0.58, -8), (cash, 0.5, 0.4, 0.6, 0)]), "Shop_Cash2.png")
    save(compose([
        (cash, 0.25, 0.68, 0.5, 6), (cash, 0.5, 0.7, 0.5, 0), (cash, 0.75, 0.68, 0.5, -6),
        (cash, 0.37, 0.48, 0.5, 4), (cash, 0.63, 0.48, 0.5, -4), (cash, 0.5, 0.29, 0.52, 0),
    ]), "Shop_Cash3.png")
    save(compose([
        (cash, 0.3, 0.3, 0.42, 14), (cash, 0.52, 0.24, 0.44, -6), (cash, 0.72, 0.32, 0.4, -16),
        (chest, 0.5, 0.6, 0.72, 0),
        (cash, 0.18, 0.8, 0.36, 10), (cash, 0.84, 0.8, 0.36, -10),
    ]), "Shop_Cash4.png")
    save(compose([
        (gold, 0.26, 0.3, 0.42, 16), (cash, 0.5, 0.2, 0.44, -4), (gold, 0.74, 0.3, 0.42, -14),
        (cash, 0.38, 0.34, 0.4, 4), (cash, 0.63, 0.36, 0.4, -6),
        (chest, 0.5, 0.62, 0.74, 0),
        (gold, 0.14, 0.8, 0.36, 12), (cash, 0.3, 0.86, 0.34, -4), (cash, 0.72, 0.86, 0.34, 6), (gold, 0.87, 0.8, 0.36, -12),
    ]), "Shop_Cash5.png")

    # speed tiers: shoes -> shoe pile -> box of shoes -> chest of shoes with a bolt
    save(compose([(shoe, 0.5, 0.55, 0.78, 0)]), "Shop_Speed1.png")
    save(compose([(shoe, 0.38, 0.6, 0.62, 6), (shoe, 0.62, 0.5, 0.62, -6)]), "Shop_Speed2.png")
    save(compose([(shoe, 0.3, 0.64, 0.54, 8), (shoe, 0.7, 0.64, 0.54, -8), (shoe, 0.5, 0.42, 0.58, 0)]), "Shop_Speed3.png")
    save(compose([
        (shoe, 0.22, 0.68, 0.46, 10), (shoe, 0.5, 0.7, 0.48, 0), (shoe, 0.78, 0.68, 0.46, -10),
        (shoe, 0.36, 0.46, 0.46, 6), (shoe, 0.64, 0.46, 0.46, -6), (shoe, 0.5, 0.26, 0.46, 0),
    ]), "Shop_Speed4.png")
    save(compose([
        (shoe, 0.3, 0.3, 0.42, 18), (shoe, 0.7, 0.3, 0.42, -18), (shoe, 0.5, 0.22, 0.44, 0),
        (box, 0.5, 0.62, 0.68, 0),
        (shoe, 0.16, 0.8, 0.36, 10), (shoe, 0.84, 0.8, 0.36, -10),
    ]), "Shop_Speed5.png")
    save(compose([
        (shoe, 0.24, 0.3, 0.42, 18), (bolt, 0.5, 0.18, 0.44, 0), (shoe, 0.76, 0.3, 0.42, -18),
        (shoe, 0.4, 0.34, 0.38, 6), (shoe, 0.62, 0.36, 0.38, -6),
        (chest, 0.5, 0.63, 0.74, 0),
        (shoe, 0.13, 0.8, 0.36, 12), (shoe, 0.3, 0.87, 0.32, -4), (shoe, 0.72, 0.87, 0.32, 6), (shoe, 0.88, 0.8, 0.36, -12),
    ]), "Shop_Speed6.png")

    # passes / featured
    save(compose([(cash, 0.42, 0.58, 0.66, 8), (gold, 0.6, 0.44, 0.62, -8)]), "Shop_PassMoney.png")
    save(compose([(bolt, 0.5, 0.52, 0.8, 0)]), "Shop_PassSpeed.png")
    save(compose([(clover, 0.5, 0.52, 0.8, 0)]), "Shop_PassLuck.png")
    save(compose([(cash, 0.3, 0.68, 0.46, 10), (cash, 0.5, 0.74, 0.42, -4), (magnet, 0.62, 0.38, 0.62, -30)]), "Shop_PassAuto.png")
    save(compose([(vip, 0.5, 0.52, 0.8, 0)]), "Shop_VIP.png")
    save(compose([(crown, 0.5, 0.52, 0.8, 0)]), "Shop_Crown.png")
    save(compose([(planet, 0.44, 0.56, 0.76, 0), (clover, 0.7, 0.32, 0.46, 12)]), "Shop_ServerLuck.png")


if __name__ == "__main__":
    main()
