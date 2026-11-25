# TikTok profile banner for Steal a Present! (2026-11-25)
# 1920 x 1080 (16:9). TikTok has no official banner size; 1920x1080 is the common recommendation.
# The avatar / name / buttons cover the middle, so the main art sits on the left and right,
# and the title sits in the top band.
# Run: python Assets/Marketing/make_tiktok_banner.py
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
THUMBS = os.path.join(ROOT, "Renders", "Thumbnails")
OUT = os.path.join(ROOT, "Renders", "Marketing")
os.makedirs(OUT, exist_ok=True)

W, H = 1920, 1080
FONT = r"C:\Windows\Fonts\seguibl.ttf"


def load(name):
    return Image.open(os.path.join(THUMBS, name)).convert("RGB")


def cover(img, box, w, h):
    """crop `box` (l, t, r, b) from img and scale it to fill w x h"""
    c = img.crop(box)
    s = max(w / c.width, h / c.height)
    c = c.resize((round(c.width * s), round(c.height * s)), Image.LANCZOS)
    l = (c.width - w) // 2
    t = (c.height - h) // 2
    return c.crop((l, t, l + w, t + h))


# --- panels: slanted strips (left / middle / right) ---
SLANT = 140  # how far the dividers lean
CUTS = [(0, 0), (640, 640 - SLANT), (1280, 1280 - SLANT), (W + SLANT, W)]  # (x at top, x at bottom)
panels = [
    ("Thumb_PenguinSquad.png", (1330, 0, 2420, 1520)),   # thief on a snowboard with a gold present
    ("Thumb_AncientOpening.png", (820, 420, 1880, 1520)),  # present bursting open (sits under the avatar)
    ("Thumb_KrampusNight.png", (1000, 0, 2060, 1520)),   # Krampus chasing
]

canvas = Image.new("RGB", (W, H))
for i, (name, box) in enumerate(panels):
    x0 = min(CUTS[i]) - 10
    x1 = max(CUTS[i + 1]) + 10
    art = cover(load(name), box, x1 - x0, H)
    if i == 2:  # Krampus: shift the art down so his face sits under the title (top filled with a blur)
        drop = 150
        back = art.filter(ImageFilter.GaussianBlur(30))
        top = Image.new("RGB", art.size)
        top.paste(art.crop((0, 0, art.width, art.height - drop)), (0, drop))
        fade = Image.new("L", (1, art.height), 0)
        for yy in range(art.height):  # soft edge from the blur into the shifted art
            fade.putpixel((0, yy), max(0, min(255, int((yy - drop) / 120 * 255))))
        art = Image.composite(top, back, fade.resize(art.size))
    if i == 1:  # middle panel: dimmer, so the profile picture + name read on top of it
        art = Image.blend(art, Image.new("RGB", art.size, (20, 18, 60)), 0.35)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon([
        (CUTS[i][0], 0), (CUTS[i + 1][0], 0), (CUTS[i + 1][1], H), (CUTS[i][1], H)], fill=255)
    layer = Image.new("RGB", (W, H))
    layer.paste(art, (x0, 0))
    canvas.paste(layer, (0, 0), mask)

# white + gold divider lines
d = ImageDraw.Draw(canvas)
for top, bot in CUTS[1:3]:
    d.line([(top, -5), (bot, H + 5)], fill=(255, 255, 255), width=16)
    d.line([(top, -5), (bot, H + 5)], fill=(255, 196, 40), width=7)

# dark gradient at the top for the title
grad = Image.new("L", (1, H))
for y in range(H):
    grad.putpixel((0, y), max(0, int(200 * (1 - y / 360)))) if y < 360 else grad.putpixel((0, y), 0)
canvas = Image.composite(Image.new("RGB", (W, H), (10, 8, 30)), canvas, grad.resize((W, H)))


# --- title: STEAL A PRESENT! (red + gold, thick black outline, soft glow) ---
def fitted_font(text, max_w, size):
    while size > 20:
        f = ImageFont.truetype(FONT, size)
        if f.getbbox(text)[2] - f.getbbox(text)[0] <= max_w:
            return f
        size -= 4
    return ImageFont.truetype(FONT, size)


def gradient_text(img, text, font, cx, y, top_col, bot_col, stroke=14):
    bbox = font.getbbox(text, stroke_width=stroke)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = cx - tw // 2 - bbox[0]
    # glow
    glow = Image.new("L", img.size, 0)
    ImageDraw.Draw(glow).text((x, y), text, font=font, fill=255, stroke_width=stroke + 10, stroke_fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(22))
    img.paste(Image.new("RGB", img.size, (255, 200, 60)), (0, 0), glow.point(lambda v: int(v * 0.55)))
    # drop shadow + outline
    ImageDraw.Draw(img).text((x + 8, y + 12), text, font=font, fill=(0, 0, 0), stroke_width=stroke, stroke_fill=(0, 0, 0))
    ImageDraw.Draw(img).text((x, y), text, font=font, fill=(0, 0, 0), stroke_width=stroke, stroke_fill=(12, 10, 24))
    # gradient fill
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).text((x, y), text, font=font, fill=255)
    fill = Image.new("RGB", img.size)
    fd = ImageDraw.Draw(fill)
    y0, y1 = y + bbox[1], y + bbox[3]
    for yy in range(max(0, y0), min(img.height, y1 + 1)):
        t = (yy - y0) / max(1, y1 - y0)
        fd.line([(0, yy), (img.width, yy)], fill=tuple(int(a + (b - a) * t) for a, b in zip(top_col, bot_col)))
    img.paste(fill, (0, 0), m)
    # shine on the top half of the letters
    shine = Image.new("L", img.size, 0)
    sd = ImageDraw.Draw(shine)
    sd.rectangle([0, y0, img.width, y0 + (y1 - y0) * 0.38], fill=70)
    img.paste(Image.new("RGB", img.size, (255, 255, 255)), (0, 0), Image.composite(shine, Image.new("L", img.size, 0), m))
    return y + th


title_font = fitted_font("STEAL A PRESENT!", 1500, 190)
bottom = gradient_text(canvas, "STEAL A PRESENT!", title_font, W // 2, 30, (255, 236, 120), (255, 120, 20))

# subtitle pill: PLAY NOW ON ROBLOX
sub = "PLAY NOW ON ROBLOX"
sf = ImageFont.truetype(FONT, 54)
sb = sf.getbbox(sub)
pw, ph = sb[2] - sb[0] + 90, sb[3] - sb[1] + 44
px, py = W // 2 - pw // 2, bottom + 26
d = ImageDraw.Draw(canvas)
d.rounded_rectangle([px + 6, py + 8, px + pw + 6, py + ph + 8], radius=ph // 2, fill=(0, 0, 0))
d.rounded_rectangle([px, py, px + pw, py + ph], radius=ph // 2, fill=(225, 30, 50), outline=(12, 10, 24), width=7)
d.rounded_rectangle([px + 10, py + 8, px + pw - 10, py + ph // 2], radius=ph // 3, fill=(245, 80, 95))
d.text((W // 2 - (sb[2] - sb[0]) // 2 - sb[0], py + 20 - sb[1] + 2), sub, font=sf, fill=(255, 255, 255),
       stroke_width=4, stroke_fill=(90, 0, 15))

out = os.path.join(OUT, "TikTok_Banner_1920x1080.png")
canvas.save(out, optimize=True)
canvas.convert("RGB").save(out.replace(".png", ".jpg"), quality=92)
print(out, os.path.getsize(out) // 1024, "KB")
