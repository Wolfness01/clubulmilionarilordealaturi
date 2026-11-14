# Draws T_UI_Stud.png: one LEGO-style stud per 128x128 tile, white/black with alpha,
# so it reads on any colour (laid over the side panel bars, ImageLabel ScaleType Tile).
# Run: python make_stud_tile.py
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

S = 4  # supersampling
N = 128 * S
C = N // 2
R = int(34 * S)

img = Image.new("RGBA", (N, N), (0, 0, 0, 0))

# soft drop shadow down-right
sh = Image.new("RGBA", (N, N), (0, 0, 0, 0))
d = ImageDraw.Draw(sh)
o = int(7 * S)
d.ellipse((C - R + o, C - R + o, C + R + o, C + R + o), fill=(0, 0, 0, 80))
sh = sh.filter(ImageFilter.GaussianBlur(3 * S))
img.alpha_composite(sh)

# stud side (darker ring) and top face
d = ImageDraw.Draw(img)
d.ellipse((C - R, C - R + int(3 * S), C + R, C + R + int(3 * S)), fill=(0, 0, 0, 55))
d.ellipse((C - R, C - R, C + R, C + R), fill=(255, 255, 255, 38))

# highlight crescent top-left
hl = Image.new("RGBA", (N, N), (0, 0, 0, 0))
hd = ImageDraw.Draw(hl)
hd.ellipse((C - R + int(4 * S), C - R + int(4 * S), C + R - int(4 * S), C + R - int(4 * S)), fill=(255, 255, 255, 95))
cut = Image.new("L", (N, N), 0)
cd = ImageDraw.Draw(cut)
cd.ellipse((C - R + int(10 * S), C - R + int(10 * S), C + R + int(4 * S), C + R + int(4 * S)), fill=255)
hl.putalpha(Image.composite(Image.new("L", (N, N), 0), hl.getchannel("A"), cut))
img.alpha_composite(hl)

# thin dark outline
d.ellipse((C - R, C - R, C + R, C + R), outline=(0, 0, 0, 45), width=int(2 * S))

img = img.resize((128, 128), Image.LANCZOS)
out = Path(__file__).with_name("T_UI_Stud.png")
img.save(out)
print(out)
