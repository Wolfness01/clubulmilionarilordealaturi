"""Universal enemy-alert sound: two pea-whistle blasts (short + long) over a low thump. Pure stdlib."""
import math, random, struct, sys, wave

SR = 44100
out_path = sys.argv[1]
random.seed(7)


def whistle(dur, base=2950.0):
    n = int(dur * SR)
    buf = [0.0] * n
    phase = 0.0
    lp = 0.0
    for i in range(n):
        t = i / SR
        glide = 1.0 - 0.12 * math.exp(-t / 0.018)          # quick pitch rise at the start
        trill = math.sin(2 * math.pi * 39.0 * t)           # the pea rattling
        f = base * glide + 170.0 * trill
        phase += 2 * math.pi * f / SR
        amp = 1.0 - 0.42 * (0.5 + 0.5 * math.sin(2 * math.pi * 39.0 * t + 1.3))
        lp += 0.35 * (random.uniform(-1, 1) - lp)          # breath noise
        s = math.sin(phase) + 0.16 * math.sin(2 * phase) + 0.05 * math.sin(3 * phase) + 0.10 * lp
        env = min(1.0, t / 0.012) * min(1.0, (dur - t) / 0.035)
        buf[i] = s * amp * env
    return buf


def thump(dur=0.32):
    n = int(dur * SR)
    buf = [0.0] * n
    phase = 0.0
    for i in range(n):
        t = i / SR
        f = 55.0 + 95.0 * math.exp(-t / 0.05)
        phase += 2 * math.pi * f / SR
        buf[i] = math.sin(phase) * math.exp(-t / 0.09) * min(1.0, t / 0.004)
    return buf


total = int(0.95 * SR)
mix = [0.0] * total


def add(buf, at, gain):
    start = int(at * SR)
    for i, v in enumerate(buf):
        if start + i < total:
            mix[start + i] += v * gain


add(thump(), 0.0, 0.55)
add(whistle(0.15), 0.02, 0.8)
add(whistle(0.55, 3020.0), 0.24, 0.8)

peak = max(abs(v) for v in mix)
with wave.open(out_path, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(b"".join(struct.pack("<h", int(v / peak * 0.85 * 32767)) for v in mix))
print("wrote", out_path, round(total / SR, 2), "s")
