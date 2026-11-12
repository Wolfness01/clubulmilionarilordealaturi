"""Universal enemy-alert sound, horn version: two blasts (short + long) of a three-note air horn chord.
Pure stdlib:  python make_horn.py [EnemyAlertHorn.wav]"""
import math, os, struct, sys, wave

SR = 44100
out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "EnemyAlertHorn.wav")

CHORD = (311.1, 370.0, 466.2)  # D#4 F#4 A#4: the uneasy chord of a train / air horn
HARMONICS = 14


def blast(dur):
    n = int(dur * SR)
    buf = [0.0] * n
    phases = [0.0] * len(CHORD)
    for i in range(n):
        t = i / SR
        scoop = 1.0 - 0.035 * math.exp(-t / 0.03)           # pitch scoops up into the note
        bright = 0.55 + 0.45 * min(1.0, t / 0.06)            # opens up after the attack
        env = min(1.0, t / 0.035) * min(1.0, (dur - t) / 0.11)
        s = 0.0
        for k, f in enumerate(CHORD):
            vib = 1.0 + 0.003 * math.sin(2 * math.pi * (4.6 + 0.7 * k) * t + k)
            phases[k] += 2 * math.pi * f * scoop * vib / SR
            p = phases[k]
            for h in range(1, HARMONICS + 1):
                s += math.sin(h * p) * (bright ** (h - 1)) / (h ** 0.85)
        buf[i] = math.tanh(0.55 * s) * env                   # brassy grit
    return buf


total = int(1.2 * SR)
mix = [0.0] * total


def add(buf, at):
    start = int(at * SR)
    for i, v in enumerate(buf):
        if start + i < total:
            mix[start + i] += v


add(blast(0.22), 0.01)
add(blast(0.78), 0.33)

peak = max(abs(v) for v in mix)
with wave.open(out_path, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(b"".join(struct.pack("<h", int(v / peak * 0.85 * 32767)) for v in mix))
print("wrote", out_path, round(total / SR, 2), "s")
