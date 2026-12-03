# Steal a Present! phonk-style edits from the live-game recording (raw/session1_fixed.mkv), 1080x1920, 60 fps, silent.
#   python make_phonk_edits.py [name ...]
# Every cut sits on a 130 BPM grid (one beat = 0.4615 s), so any phonk sound near 130 BPM lines up in the TikTok app.
# Shot = (beats, source second, speed, effects, big text). Effects:
#   punch  zoom kick at the cut      shake  camera shake        flash  white flash at the cut
#   invert one inverted frame        rgb    colour split        wide   show more of the frame (blurred fill)
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "raw", "session1_fixed.mkv")
WORK = os.path.join(HERE, "work", "phonk")
W, H, FPS = 1080, 1920, 60
BEAT = 60 / 130
IMPACT = "C\\:/Windows/Fonts/impact.ttf"


def S(beats, src, fx="", text="", speed=1.0):
    return dict(beats=beats, src=src, speed=speed, fx=set(fx.split()), text=text)


EDITS = {
    "11_phonk_admin": dict(line="1 in 10 billion btw", ly=0.06, shots=[
        S(4, 23.0, "wide"), S(3, 25.0, "wide"), S(1, 27.6, "flash wide"), S(2, 29.0, "punch wide"), S(1, 30.2, "punch wide"),
        S(1, 31.0, "punch wide"), S(1, 32.0, "invert wide"), S(1, 33.0, "punch wide"), S(1, 34.0, "punch rgb wide"),
        S(1, 35.0, "shake wide"), S(1, 36.0, "wide"),
        S(4, 36.9, "flash punch shake wide", "1 IN 10.2 BILLION"), S(4, 38.0, "punch wide", "1 IN 10.2 BILLION", speed=0.6),
    ]),
    "12_phonk_butter": dict(line="it was just butter", ly=0.06, shots=[
        S(4, 64.0, "wide"), S(3, 66.0, "wide"), S(1, 69.6, "flash wide"), S(2, 71.0, "punch wide"), S(1, 72.2, "punch wide"),
        S(1, 73.0, "punch wide"), S(1, 74.0, "invert wide"), S(1, 75.0, "punch rgb wide"), S(1, 76.0, "shake wide"),
        S(4, 76.9, "flash punch shake wide", "1 IN 992 MILLION"), S(4, 78.0, "punch wide", "1 IN 992 MILLION", speed=0.6),
    ]),
    "13_phonk_gold_ufo": dict(line="gold toy ufo btw", ly=0.06, shots=[
        S(4, 87.0, "wide"), S(3, 89.0, "wide"), S(1, 92.6, "wide"), S(1, 93.0, "flash punch wide"), S(1, 95.0, "punch wide"),
        S(1, 96.0, "punch wide"), S(1, 97.0, "invert wide"), S(1, 98.0, "punch rgb wide"), S(1, 99.0, "shake wide"),
        S(4, 100.0, "flash punch shake wide", "1 IN 679 MILLION"), S(4, 101.0, "punch wide", "1 IN 679 MILLION", speed=0.6),
    ]),
    "14_phonk_telescope": dict(line="watch the number", ly=0.06, shots=[
        S(4, 113.0, "wide"), S(3, 115.0, "wide"), S(1, 119.0, "wide"), S(1, 120.0, "flash punch wide"), S(1, 121.0, "punch wide"),
        S(1, 122.0, "punch wide"), S(1, 123.0, "invert wide"), S(1, 124.0, "punch rgb wide"), S(1, 125.0, "shake wide"),
        S(4, 126.0, "flash punch shake wide", "1 IN 49.8 MILLION"), S(4, 127.0, "punch wide", "1 IN 49.8 MILLION", speed=0.6),
    ]),
    "15_phonk_escape": dict(line="legendary present btw", shots=[
        S(4, 323.0), S(2, 327.0, "punch"), S(2, 329.0, "punch"), S(2, 330.0, "flash punch shake"),
        S(2, 334.0, "shake"), S(2, 336.0, "shake rgb"), S(1, 338.0, "punch shake"), S(1, 339.0, "invert shake"),
        S(2, 340.0, "shake"), S(2, 342.0, "punch"),
        S(4, 343.8, "flash punch shake", "LEGENDARY"), S(2, 344.5, "punch", "LEGENDARY", speed=0.5),
    ]),
    "16_phonk_caught": dict(line="i was so close", shots=[
        S(4, 294.0), S(2, 296.0, "punch"), S(2, 298.5, "punch"), S(2, 300.0, "punch rgb"), S(2, 302.0, "shake"),
        S(1, 304.0, "shake"), S(1, 305.0, "flash shake"), S(1, 305.6, "invert shake"), S(1, 306.2, "shake rgb"),
        S(4, 307.0, "flash punch shake", "SO CLOSE"), S(4, 307.6, "punch", "SO CLOSE", speed=0.5),
    ]),
    "17_phonk_santa": dict(line="santa dropped this btw", shots=[
        S(4, 397.5, "punch"), S(2, 403.0), S(2, 409.0), S(2, 411.5, "flash punch"), S(2, 412.5, "punch shake"),
        S(2, 413.5, "punch"), S(2, 427.0, "flash punch"), S(2, 431.0), S(1, 433.5, "punch"), S(1, 434.5, "shake rgb"),
        S(1, 435.3, "invert shake"), S(1, 436.0, "shake"),
        S(4, 436.8, "flash punch shake", "SPECIAL PRESENT"), S(2, 438.0, "punch", "SPECIAL PRESENT", speed=0.6),
    ]),
    "18_phonk_lucky": dict(line="legendary turned gold", ly=0.06, shots=[
        S(2, 443.5), S(2, 444.6, "flash punch"), S(4, 446.5, "wide"), S(2, 449.0, "wide"), S(1, 452.4, "flash wide"),
        S(1, 453.0, "punch wide"), S(1, 454.0, "punch wide"), S(1, 454.6, "invert wide"), S(1, 455.0, "punch rgb wide"),
        S(1, 455.6, "shake wide"),
        S(4, 456.0, "flash punch shake wide", "1 IN 40,300"), S(4, 457.0, "punch wide", "1 IN 40,300", speed=0.6),
    ]),
    "19_phonk_blizzard": dict(line="2x presents btw", shots=[
        S(4, 579.0, "flash"), S(2, 581.0, "punch"), S(2, 585.0), S(2, 587.0, "punch"), S(2, 590.0, "punch rgb"),
        S(2, 593.0, "punch"), S(1, 595.5, "punch"), S(1, 596.3, "flash shake"), S(1, 597.0, "invert shake"),
        S(1, 598.0, "shake"), S(2, 599.0, "shake rgb"), S(2, 601.0, "shake"),
        S(4, 606.1, "flash punch shake"), S(2, 607.0, "punch", speed=0.6),
    ]),
    "20_phonk_grind": dict(line="the grind is real", shots=[
        S(2, 481.0, "punch"), S(2, 483.0, "punch"), S(2, 485.0, "punch rgb"), S(2, 487.5, "punch"), S(2, 490.0, "punch"),
        S(1, 493.0, "shake"), S(1, 542.0, "punch"), S(2, 543.2, "flash shake"), S(2, 545.0, "punch"),
        S(2, 166.5, "flash shake"), S(4, 167.8, "flash punch shake", "REBIRTH 10"), S(2, 169.0, "punch", "REBIRTH 10", speed=0.6),
    ]),
}


def shot_filter(s, frames):
    fx = s["fx"]
    pre = f"setpts=(PTS-STARTPTS)/{s['speed']},fps={FPS}"
    grade = "eq=contrast=1.18:saturation=1.4:gamma=0.97,unsharp=5:5:0.6"
    if "wide" in fx:  # 760 px of the frame, blurred fill above and below
        fg_h = round(1080 * W / 760 / 2) * 2
        base = [f"[0:v]{pre},split[a][b]",
                f"[a]crop=608:1080:656:0,scale={W}:{H},boxblur=30:2,eq=brightness=-0.25[bg]",
                f"[b]crop=760:1080:580:0,scale={W}:{fg_h}[fg]",
                f"[bg][fg]overlay=0:{(H - fg_h) // 2},{grade}"]
    else:
        base = [f"[0:v]{pre},crop=608:1080:656:0,scale={W}:{H}:flags=lanczos,{grade}"]
    z0 = 1.07 if "shake" in fx else 1.0
    punch = 0.28 if "punch" in fx else 0.0
    sh = 0.014 if "shake" in fx else 0.0
    tt = f"(on/{FPS})"
    zoom = f"{z0}+{punch}*exp(-{tt}*9)"
    x = f"iw/2-(iw/zoom/2)+{sh}*iw*sin(on*2.3*30/{FPS})*(0.5+0.5*exp(-{tt}*2))"
    y = f"ih/2-(ih/zoom/2)+{sh}*ih*0.6*cos(on*3.1*30/{FPS})*(0.5+0.5*exp(-{tt}*2))"
    chain = base[-1] + f",zoompan=z='{zoom}':x='{x}':y='{y}':d=1:s={W}x{H}:fps={FPS}"
    if "rgb" in fx:
        chain += ",rgbashift=rh=-14:bh=14:gv=6"
    if "invert" in fx:
        chain += f",negate=enable='lt(t,0.067)'"
    if "flash" in fx:
        chain += ",fade=t=in:st=0:d=0.18:color=white"
    if s["text"]:
        tf = os.path.join(WORK, f"t_{abs(hash(s['text']))}.txt")
        with open(tf, "w", encoding="utf-8") as fh:
            fh.write(s["text"])
        size = 150 if len(s["text"]) < 12 else 112
        chain += (f",drawtext=fontfile='{IMPACT}':textfile='{tf.replace(os.sep, '/').replace(':', chr(92) + ':')}'"
                  f":fontsize={size}:fontcolor=white:borderw=12:bordercolor=black"
                  f":x=(w-text_w)/2+6*sin(n*2.1*30/{FPS}):y=h*{0.875 if 'wide' in fx else 0.70}+6*cos(n*2.9*30/{FPS})")
    base[-1] = chain + f",trim=end_frame={frames},setpts=PTS-STARTPTS[v]"
    return ";\n".join(base)


# Ending on every edit (user 2026-12-03: end with "out now on Roblox, go try it"): 8 beats, big text.
ENDING = [S(4, 436.9, "flash punch", "STEAL A PRESENT"), S(4, 412.3, "flash punch", "OUT NOW ON ROBLOX")]
for _e in EDITS.values():
    _e["shots"] = _e["shots"] + ENDING


def build(name):
    edit = EDITS[name]
    os.makedirs(WORK, exist_ok=True)
    parts, pos = [], 0.0
    for i, s in enumerate(edit["shots"]):
        f0, f1 = round(pos * BEAT * FPS), round((pos + s["beats"]) * BEAT * FPS)
        pos += s["beats"]
        frames = f1 - f0
        script = os.path.join(WORK, f"{name}_{i}.filter")
        with open(script, "w", encoding="utf-8") as fh:
            fh.write(shot_filter(s, frames))
        out = os.path.join(WORK, f"{name}_{i}.mp4")
        need = frames / FPS * s["speed"] + 0.3
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["src"]), "-t", f"{need:.3f}", "-i", SRC,
                        "-/filter_complex", script, "-map", "[v]", "-frames:v", str(frames),
                        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), out],
                       check=True)
        parts.append(out)
    lst = os.path.join(WORK, f"{name}.txt")
    with open(lst, "w", encoding="utf-8") as fh:
        fh.writelines(f"file '{p.replace(os.sep, '/')}'\n" for p in parts)
    # the casual line from the inspo videos, small, middle of the screen, the whole time
    tf = os.path.join(WORK, f"{name}_line.txt")
    with open(tf, "w", encoding="utf-8") as fh:
        fh.write(edit["line"])
    esc = tf.replace(os.sep, "/").replace(":", "\\:")
    final = os.path.join(HERE, f"TikTok_{name}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                    "-vf", f"drawtext=fontfile='{IMPACT}':textfile='{esc}':fontsize=62:fontcolor=white"
                           f":borderw=6:bordercolor=black:x=(w-text_w)/2:y=h*{edit.get('ly', 0.47)}",
                    "-map", "0:v", "-map", "1:a", "-shortest", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", final], check=True)
    print(final, f"{pos:g} beats = {pos * BEAT:.1f}s")


if __name__ == "__main__":
    for n in (sys.argv[1:] or EDITS):
        build(n)
