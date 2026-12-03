# Voiceover edits for Steal a Present!: the ElevenLabs "Adam" voice over the live-game recording, with word captions.
# Same engine as Steal an Alien Egg's make_voice_edits.py (see that repo's Renders/TikTok/TIKTOK.md).
#   python make_voice_edits.py [name ...]      voices: work/voice/<name>.mp3
# shots = cuts(end, (voice second, source second in raw/session1_fixed.mkv, fx[, speed]), ...)
# Effects: punch (zoom kick at the cut), flash, shake, wide (show more of the frame, blurred fill).
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "raw", "session1_fixed.mkv")
WORK = os.path.join(HERE, "work", "voiceedit")
VOICE = os.path.join(HERE, "work", "voice")
W, H, FPS = 1080, 1920, 60
OFFSET = 0.3
CAP_Y = 0.83  # below the reveal card's name, above its AWESOME button
CAPFONT = "C\\:/Windows/Fonts/seguibl.ttf"
YELLOW = r"\d|billion|million|thousand|admin|gold|legendary|santa|blizzard|night|rebirth|guard"


def S(dur, src, fx="punch", speed=1.0):
    return dict(dur=dur, src=src, speed=speed, fx=set(fx.split()))


def cuts(end, *shots):
    """shots as (voice second the shot starts at, source second, fx, speed); the first starts at 0, the last runs to `end`"""
    starts = [0.0] + [t + OFFSET for t, *_ in shots[1:]] + [end + OFFSET + 0.6]
    return [S(round(starts[i + 1] - starts[i], 3), src, *rest) for i, (_, src, *rest) in enumerate(shots)]


EDITS = {
    "01_voice_pov_steal": dict(voice="p01.mp3", cta="run", lines=[
        (0.08, 2.70, "POV: you just stole a present right in front of the guard."), (2.87, 3.50, "Now run."),
        (3.70, 5.70, "Make it to the safe zone, and it's yours.")],
        shots=cuts(5.70, (0, 327.0, "punch"), (0.9, 330.0, "flash punch"), (2.87, 334.0, "shake"), (3.70, 338.0, "shake"),
                   (4.6, 343.3, "flash punch"))),
    "02_voice_10_billion": dict(voice="p02.mp3", cta="pull", lines=[
        (0, 2.62, "This is what a 1 in 10 billion pull looks like."), (3.43, 4.30, "Watch the number."),
        (4.57, 5.64, "1 in a billion."), (5.88, 6.77, "7 billion."), (7.19, 8.43, "10.2 billion."), (8.96, 9.62, "ADMIN.")],
        shots=cuts(9.62, (0, 23.0, ""), (1.6, 25.5, "punch"), (3.43, 29.2, "punch"), (4.57, 33.8, "punch"),
                   (5.88, 34.9, "punch"), (7.19, 36.6, "flash punch"), (8.96, 38.0, "shake"))),
    "03_voice_caught": dict(voice="p03.mp3", cta="run", lines=[
        (0, 2.2, "I was one second away from the safe zone."), (2.2, 3.53, "Then the guard caught me."),
        (3.93, 5.15, "Present gone.")],
        shots=cuts(5.15, (0, 300.0, ""), (1.2, 303.0, "punch"), (2.2, 305.0, "flash shake"), (3.93, 307.0, "flash punch"))),
    "04_voice_santa": dict(voice="p04.mp3", cta="try", lines=[
        (0, 2.33, "If you hear ho ho ho, drop everything."), (2.82, 5.69, "Santa just dropped a special present on a random plot."),
        (6.15, 7.19, "First one to grab it,"), (7.53, 7.91, "keeps it.")],
        shots=cuts(7.91, (0, 411.5, "punch"), (2.82, 427.0, "flash punch"), (4.3, 431.0, ""), (6.15, 434.0, "punch"),
                   (7.53, 436.8, "flash punch"))),
    "05_voice_lucky": dict(voice="p05.mp3", cta="pull", lines=[
        (0, 2.65, "My Legendary present just mutated to Gold."), (3.03, 3.81, "Then I opened it."),
        (4.32, 5.56, "1 in 40 thousand."), (5.68, 6.87, "Igloo Playhouse.")],
        shots=cuts(6.87, (0, 444.6, "flash punch"), (1.4, 446.5, ""), (3.03, 449.0, "punch"), (4.32, 453.0, "flash punch"),
                   (5.68, 456.0, "flash punch"))),
    "06_voice_night": dict(voice="p06.mp3", cta="try", lines=[
        (0, 1.07, "Nobody tells you this."), (1.47, 4.51, "At night, presents unwrap 5 times faster."),
        (5.01, 6.51, "But it only lasts 1 minute."), (6.86, 7.62, "So be ready.")],
        shots=cuts(7.62, (0, 189.8, "flash punch"), (1.47, 191.5, "punch"), (3.0, 195.0, ""), (5.01, 200.0, "punch"),
                   (6.86, 202.5, "punch"))),
    "07_voice_blizzard": dict(voice="p07.mp3", cta="run", lines=[
        (0.09, 2.09, "When the blizzard hits, run to the plots."),
        (2.56, 6.86, "Every plot gets double presents, and double the mutation chance."), (7.17, 8.03, "Grab one, and get out.")],
        shots=cuts(8.03, (0, 579.0, "flash"), (2.56, 585.0, "punch"), (4.3, 590.0, ""), (5.6, 594.0, "punch"),
                   (7.17, 598.0, "shake"))),
    "08_voice_treadmill": dict(voice="p08.mp3", cta="try", lines=[
        (0.08, 2.18, "This is why everyone grinds the treadmill."), (2.47, 5.13, "More speed, and no guard can catch you."),
        (5.54, 6.40, "Then rebirth."), (6.77, 9.47, "Rebirth 10, 11 times the cash.")],
        shots=cuts(9.47, (0, 481.0, "punch"), (1.2, 484.0, "punch"), (2.47, 300.0, ""), (3.8, 336.0, "shake"),
                   (5.54, 542.0, "punch"), (6.77, 166.8, "flash punch"))),
    "09_voice_number": dict(voice="p09.mp3", cta="pull", lines=[
        (0, 0.93, "Watch this number."), (1.46, 2.32, "It keeps climbing."), (2.77, 3.67, "7 million."),
        (4.09, 4.82, "10 million."), (5.15, 6.55, "24 million."), (6.89, 8.47, "1 in 50 million.")],
        shots=cuts(8.47, (0, 113.0, ""), (1.46, 116.5, "punch"), (2.77, 122.8, "flash punch"), (4.09, 123.8, "punch"),
                   (5.15, 124.8, "punch"), (6.89, 125.8, "flash punch"))),
    "10_voice_three_things": dict(voice="p10.mp3", cta="try", lines=[
        (0.1, 2.81, "3 things nobody tells you about Steal a Present."), (3.02, 3.51, "One."),
        (3.96, 6.06, "Santa drops special presents."), (6.40, 7.81, "Two. Blizzards double every plot."),
        (8.26, 8.68, "Three."), (8.98, 11.34, "If the guard catches you, the present is gone.")],
        shots=cuts(11.34, (0, 386.0, "punch"), (1.4, 300.0, ""), (3.02, 412.5, "flash punch"), (6.40, 579.5, "flash punch"),
                   (8.26, 305.0, "shake"), (9.6, 307.0, "flash punch"))),
}

# Endings (user 2026-12-03: say it's out now on Roblox and to try it). Voices work/voice/cta_<key>.mp3.
CTA = {
    "try": dict(voice="cta_try.mp3", end=3.29, lines=[(0, 3.29, "Steal a Present is out now on Roblox. Go try it yourself.")],
                shots=[(0, 606.1, "flash punch"), (1.7, 456.5, "flash punch")]),
    "pull": dict(voice="cta_pull.mp3", end=3.62, lines=[(0, 0.84, "Can you pull one?"),
                                                        (1.10, 3.62, "Steal a Present is out now on Roblox.")],
                 shots=[(0, 23.5, "punch"), (1.10, 76.8, "flash punch")]),
    "run": dict(voice="cta_run.mp3", end=4.09, lines=[(0, 1.15, "Think you can outrun them?"),
                                                      (1.55, 4.09, "Steal a Present is out now on Roblox.")],
                shots=[(0, 336.0, "shake"), (1.55, 344.2, "flash punch"), (2.9, 437.0, "punch")]),
}

def shot_filter(s, frames):
    fx = s["fx"]
    pre = f"setpts=(PTS-STARTPTS)/{s['speed']},fps={FPS}"
    grade = "eq=contrast=1.1:saturation=1.25"
    if "wide" in fx:
        fg_h = round(1080 * W / 760 / 2) * 2
        base = [f"[0:v]{pre},split[a][b]",
                f"[a]crop=608:1080:656:0,scale={W}:{H},boxblur=30:2,eq=brightness=-0.25[bg]",
                f"[b]crop=760:1080:580:0,scale={W}:{fg_h}[fg]",
                f"[bg][fg]overlay=0:{(H - fg_h) // 2},{grade}"]
    else:
        base = [f"[0:v]{pre},crop=608:1080:656:0,scale={W}:{H}:flags=lanczos,{grade}"]
    z0 = 1.06 if "shake" in fx else 1.0
    punch = 0.14 if "punch" in fx else 0.0
    sh = 0.01 if "shake" in fx else 0.0
    tt = f"(on/{FPS})"
    chain = (base[-1] + f",zoompan=z='{z0}+{punch}*exp(-{tt}*8)'"
             f":x='iw/2-(iw/zoom/2)+{sh}*iw*sin(on*2.3*30/{FPS})':y='ih/2-(ih/zoom/2)+{sh}*ih*0.6*cos(on*3.1*30/{FPS})'"
             f":d=1:s={W}x{H}:fps={FPS}")
    if "flash" in fx:
        chain += ",fade=t=in:st=0:d=0.15:color=white"
    base[-1] = chain + f",trim=end_frame={frames},setpts=PTS-STARTPTS[v]"
    return ";\n".join(base)


def chunks(text, a, b):
    """split a sentence into 1-3 word captions, timed by their length"""
    words = text.split()
    groups, cur = [], []
    for w_ in words:
        if cur and len(" ".join(cur + [w_])) > 13:  # keep every caption narrower than the screen
            groups.append(" ".join(cur))
            cur = []
        cur.append(w_)
        if len(cur) == 3 or re.search(r"[,.!?]$", w_):
            groups.append(" ".join(cur))
            cur = []
    if cur:
        groups.append(" ".join(cur))
    total = sum(len(g) + 2 for g in groups)
    out, t = [], a
    for g in groups:
        d = (b - a) * (len(g) + 2) / total
        out.append((t, t + d, g))
        t += d
    return out

def build(name):
    e = EDITS[name]
    os.makedirs(WORK, exist_ok=True)
    shots, lines = list(e["shots"]), list(e["lines"])
    cta_at = None
    if e.get("cta"):  # the ending starts right after the main part
        c = CTA[e["cta"]]
        cta_at = sum(sh["dur"] for sh in shots) + 0.05
        starts = [t for t, *_ in c["shots"]] + [c["end"] + 0.8]
        shots[-1] = dict(shots[-1], dur=shots[-1]["dur"] + 0.05)
        shots += [S(round(starts[i + 1] - starts[i], 3), src, *rest) for i, (_, src, *rest) in enumerate(c["shots"])]
        lines += [(a + cta_at - OFFSET, b + cta_at - OFFSET, t) for a, b, t in c["lines"]]
    parts, pos = [], 0.0
    for i, s in enumerate(shots):
        f0, f1 = round(pos * FPS), round((pos + s["dur"]) * FPS)
        pos += s["dur"]
        script = os.path.join(WORK, f"{name}_{i}.filter")
        with open(script, "w", encoding="utf-8") as fh:
            fh.write(shot_filter(s, f1 - f0))
        out = os.path.join(WORK, f"{name}_{i}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["src"]), "-t", f"{s['dur'] * s['speed'] + 0.3:.3f}",
                        "-i", SRC, "-/filter_complex", script, "-map", "[v]", "-frames:v", str(f1 - f0),
                        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), out],
                       check=True)
        parts.append(out)
    lst = os.path.join(WORK, f"{name}.txt")
    with open(lst, "w", encoding="utf-8") as fh:
        fh.writelines(f"file '{p.replace(os.sep, '/')}'\n" for p in parts)
    # captions: 1-3 words at a time, numbers in yellow, a little pop
    draws = []
    k = 0
    for a, b, text in lines:
        for t0, t1, g in chunks(text, a + OFFSET, b + OFFSET):
            tf = os.path.join(WORK, f"{name}_c{k}.txt")
            k += 1
            with open(tf, "w", encoding="utf-8") as fh:
                fh.write(g.upper())
            colour = "0xFFE14A" if re.search(YELLOW, g, re.I) else "white"
            esc = tf.replace(os.sep, "/").replace(":", "\\:")
            draws.append(f"drawtext=fontfile='{CAPFONT}':textfile='{esc}':fontsize='86+16*max(0,1-(t-{t0:.2f})*8)'"
                          f":fontcolor={colour}:borderw=9:bordercolor=black:shadowx=0:shadowy=8:shadowcolor=black@0.6"
                          f":x=(w-text_w)/2:y=h*{CAP_Y}-text_h/2:enable='between(t,{t0:.2f},{t1:.2f})'")
    # the voice is prepared on its own first (inside the big render, loudnorm sometimes fed NaN to the AAC encoder)
    wav = os.path.join(WORK, f"{name}_voice.wav")
    ins = ["-i", os.path.join(VOICE, e["voice"])]
    mix = f"[0:a]adelay={int(OFFSET * 1000)}:all=1[m]"
    if cta_at is not None:
        ins += ["-i", os.path.join(VOICE, CTA[e["cta"]]["voice"])]
        mix += f";[1:a]adelay={int(cta_at * 1000)}:all=1[c];[m][c]amix=inputs=2:duration=longest:normalize=0[mm]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex",
                    mix + f";[{"mm" if cta_at is not None else "m"}]loudnorm=I=-14:TP=-1.5:LRA=7,aresample=44100,apad,atrim=end={pos:.3f}[a]",
                    "-map", "[a]", "-c:a", "pcm_s16le", wav], check=True)
    vf = os.path.join(WORK, f"{name}_final.filter")
    with open(vf, "w", encoding="utf-8") as fh:
        fh.write("[0:v]" + ",".join(draws) + "[v]")
    final = os.path.join(HERE, f"TikTok_{name}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", wav, "-/filter_complex", vf, "-map", "[v]", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", final], check=True)
    print(final, f"{pos:.1f}s")


if __name__ == "__main__":
    for n in (sys.argv[1:] or EDITS):
        build(n)
