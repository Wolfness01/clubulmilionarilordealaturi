# "OUT NOW" cinematic trailer for Steal a Present! (2026-12-02), 16:9, no music (added by the user).
# Style taken from a reference TikTok: camera fly-throughs, letterbox bars, punchy colours,
# big "OUT NOW" in the centre the whole time, letters filled with a moving texture + white glow.
#
# Footage: Studio playtest recordings made with Assets/Marketing/trailer_camera.luau
# (Studio MCP video capture, max 30 s per take) in Renders/Marketing/Trailer_OutNow_raw/.
# Run: python Assets/Marketing/make_trailer_outnow.py
import os
import subprocess
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.path.join(ROOT, "Renders", "Marketing", "Trailer_OutNow_raw")
OUT = os.path.join(ROOT, "Renders", "Marketing", "Trailer_OutNow_1920x1080.mp4")
W, H, FPS = 1920, 1080, 30
BAR = 118  # letterbox bar height (px)
FONT = r"C:\Windows\Fonts\seguibl.ttf"
TEXT = "OUT NOW"

# (take, start s, length s) in order. Start = a moment inside the camera move of that shot.
CLIPS = [
    ("take1", 2.4, 3.2),   # gate -> plot 1, low glide
    ("takeA", 5.0, 2.6),   # rainbow present on a plot (orbit)
    ("takeA", 10.2, 2.4),  # Evil Elf walking at the camera
    ("take1", 17.0, 3.0),  # high glide down the plot 6 corridor
    ("takeA", 14.5, 2.0),  # Ice Yeti roaring
    ("takeD", 1.6, 2.6),   # Krampus, yellow eyes
    ("takeD", 6.5, 2.0),   # Frost Bird, low angle
    ("takeD", 10.9, 1.3),  # Evil Walrus (before it turns away)
    ("takeD", 15.9, 2.1),  # Evil Santa (boss), facing the camera
    ("takeC", 8.0, 3.0),   # Advent Calendar tree (orbit)
    ("takeC", 13.6, 2.0),  # treadmill
    ("takeC", 17.6, 6.0),  # finale: rise over the island
]


def run(args):
    subprocess.run(args, check=True)


def text_layers(tmp):
    """white text mask, white glow, dark shadow (RGBA PNGs, full frame)"""
    size = 300
    font = ImageFont.truetype(FONT, size)
    while True:  # fit ~58% of the frame width
        box = font.getbbox(TEXT)
        if box[2] - box[0] <= W * 0.58:
            break
        size -= 4
        font = ImageFont.truetype(FONT, size)
    box = font.getbbox(TEXT)
    tw, th = box[2] - box[0], box[3] - box[1]
    x = (W - tw) // 2 - box[0]
    y = (H - th) // 2 - box[1] - 10

    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).text((x, y), TEXT, font=font, fill=255)

    # thin white rim around the letters
    rim = mask.filter(ImageFilter.MaxFilter(9))
    # soft glow (white) and a soft dark shadow for contrast on bright snow
    glow = rim.filter(ImageFilter.GaussianBlur(22))
    shadow = mask.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(14))

    def rgba(alpha, color, gain=1.0):
        a = np.clip(np.asarray(alpha, dtype=np.float32) * gain, 0, 255).astype(np.uint8)
        img = np.zeros((H, W, 4), np.uint8)
        img[..., :3] = color
        img[..., 3] = a
        return Image.fromarray(img, "RGBA")

    paths = {}
    for name, img in {
        "mask": rgba(mask, (255, 255, 255)),
        "rim": rgba(rim, (255, 255, 255)),
        "glow": rgba(glow, (255, 255, 255), 1.6),
        "shadow": rgba(shadow, (10, 20, 60), 0.75),
    }.items():
        p = os.path.join(tmp, name + ".png")
        img.save(p)
        paths[name] = p
    return paths


def fill_texture(tmp):
    """wide diagonal Christmas gradient (red, gold, green, ice, pink) that tiles horizontally"""
    tw = W * 2
    cols = np.array([
        (235, 40, 60), (255, 200, 60), (60, 220, 120), (90, 200, 255), (200, 110, 255), (255, 90, 170),
        (235, 40, 60),
    ], np.float32)
    xs = np.arange(tw * 2 + H)  # diagonal coordinate
    u = (xs % tw) / tw * (len(cols) - 1)
    i = np.floor(u).astype(int)
    f = (u - i)[:, None]
    f = f * f * (3 - 2 * f)
    line = cols[i] * (1 - f) + cols[np.minimum(i + 1, len(cols) - 1)] * f
    yy, xx = np.mgrid[0:H, 0:tw * 2]
    img = line[(xx + yy * 0.6).astype(int)]
    # soft sparkle noise so it doesn't look flat
    rng = np.random.default_rng(7)
    noise = rng.random((H // 8, tw * 2 // 8)).astype(np.float32)
    noise = np.asarray(Image.fromarray((noise * 255).astype(np.uint8)).resize((tw * 2, H), Image.BICUBIC), np.float32) / 255
    img = img * (0.88 + 0.24 * noise[..., None])
    p = os.path.join(tmp, "fill.png")
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(p)
    return p


def main():
    with tempfile.TemporaryDirectory() as tmp:
        # 1) cut + scale every clip to the same format
        parts = []
        for n, (take, ss, dur) in enumerate(CLIPS):
            p = os.path.join(tmp, f"c{n:02d}.mp4")
            run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur), "-i", os.path.join(RAW, f"raw_{take}.mp4"),
                 "-an", "-vf", f"scale={W}:{H}:flags=lanczos,fps={FPS},setsar=1",
                 "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", p])
            parts.append(p)
        lst = os.path.join(tmp, "list.txt")
        with open(lst, "w") as f:
            f.writelines(f"file '{p}'\n" for p in parts)
        body = os.path.join(tmp, "body.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", body])
        total = sum(c[2] for c in CLIPS)

        # 2) grade + letterbox + text
        t = text_layers(tmp)
        fill = fill_texture(tmp)
        grade = ("eq=saturation=1.38:contrast=1.1:gamma=0.96,"
                 "colorbalance=bs=0.05:bm=0.03:rh=0.03,"
                 "unsharp=5:5:0.5,vignette=PI/5")
        fc = (
            f"[0:v]{grade}[g];"
            # moving fill: scroll the wide gradient to the left, crop to the frame, cut out the letters
            f"[5:v]crop={W}:{H}:x='mod(t*260\\,{W * 2})':y=0,format=rgba[fl];"
            f"[1:v]format=rgba,alphaextract[m];"
            f"[fl][m]alphamerge[letters];"
            # text fades/pops in during the first 0.35 s
            f"[4:v]format=rgba,fade=in:st=0:d=0.35:alpha=1[sh];"
            f"[3:v]format=rgba,fade=in:st=0:d=0.35:alpha=1[gl];"
            f"[2:v]format=rgba,fade=in:st=0:d=0.35:alpha=1[rim];"
            f"[letters]fade=in:st=0:d=0.35:alpha=1[let];"
            f"[g][sh]overlay=0:0[a];[a][gl]overlay=0:0[b];[b][rim]overlay=0:0[c];[c][let]overlay=0:0[d];"
            f"[d]drawbox=x=0:y=0:w={W}:h={BAR}:color=black:t=fill,"
            f"drawbox=x=0:y={H - BAR}:w={W}:h={BAR}:color=black:t=fill,"
            f"fade=in:st=0:d=0.25:color=white,fade=out:st={total - 0.6:.2f}:d=0.6[out]"
        )
        run(["ffmpeg", "-v", "error", "-y", "-i", body,
             "-loop", "1", "-i", t["mask"], "-loop", "1", "-i", t["rim"],
             "-loop", "1", "-i", t["glow"], "-loop", "1", "-i", t["shadow"],
             "-loop", "1", "-i", fill,
             "-filter_complex", fc, "-map", "[out]", "-t", f"{total:.2f}", "-r", str(FPS),
             "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT])
    print("wrote", OUT, f"{total:.1f}s")


if __name__ == "__main__":
    main()
