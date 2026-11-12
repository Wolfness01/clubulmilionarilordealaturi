"""Winter wonderland aurora skybox for Steal a Present!

Writes 6 Roblox skybox faces (1024x1024) + a panorama preview into this folder.
Run: python make_aurora_sky.py
Everything is computed from a view direction, so the faces meet without seams.
Roblox axes: +Y up. Azimuth 0 = +Z (towards the NPC plots).
"""
import math
import os

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
RES = 1024
rng = np.random.default_rng(7)
TAU = math.tau


def lerp_stops(x, stops):
    """stops = [(x, (r,g,b)), ...] sorted by x. x: array."""
    xs = np.array([s[0] for s in stops], dtype=np.float64)
    cs = np.array([s[1] for s in stops], dtype=np.float64)
    out = np.empty(x.shape + (3,))
    for c in range(3):
        out[..., c] = np.interp(x, xs, cs[:, c])
    return out


def periodic_noise(n_terms, kmin, kmax, seed):
    r = np.random.default_rng(seed)
    ks = r.integers(kmin, kmax + 1, n_terms)
    ph = r.uniform(0, TAU, n_terms)
    amp = 1.0 / np.sqrt(ks)
    amp /= amp.sum()

    def f(az):
        v = np.zeros_like(az)
        for k, p, a in zip(ks, ph, amp):
            v += a * np.sin(k * az + p)
        return v  # roughly -1..1

    return f


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- profiles
PROFILE_N = 16384
AZ_GRID = np.linspace(-math.pi, math.pi, PROFILE_N, endpoint=False)

far_noise = periodic_noise(12, 3, 22, 11)
near_noise = periodic_noise(12, 4, 26, 12)
far_h = 2.2 + 5.0 * np.clip(far_noise(AZ_GRID) * 1.7 + 0.3, 0, None) ** 1.25
near_h = 0.6 + 1.6 * np.clip(near_noise(AZ_GRID) * 1.6 + 0.25, 0, None) ** 1.1

# pine trees on the near ridge
trees = np.zeros(PROFILE_N)
for _ in range(260):
    c = rng.uniform(-math.pi, math.pi)
    h = rng.uniform(0.7, 1.7)
    w = h * rng.uniform(0.0045, 0.006)
    d = np.abs((AZ_GRID - c + math.pi) % TAU - math.pi)
    trees = np.maximum(trees, h * (1 - d / w))
near_total = near_h + trees

far_slope = np.gradient(far_h)
near_slope = np.gradient(near_h)


def lookup(profile, az):
    idx = ((az + math.pi) / TAU * PROFILE_N).astype(np.int64) % PROFILE_N
    return profile[idx]


# aurora ribbons: centre azimuth, envelope sharpness, base elev, wave amp, wave k, height, strength
RIBBONS = [
    dict(c=0.0, kappa=1.2, b0=13, amp=5, k=2, ph=0.3, H=16, s=1.25, seed=21),
    dict(c=2.0, kappa=1.6, b0=17, amp=5, k=3, ph=1.7, H=14, s=1.0, seed=22),
    dict(c=-2.1, kappa=1.8, b0=11, amp=4, k=3, ph=4.0, H=14, s=0.9, seed=23),
    dict(c=3.1, kappa=2.2, b0=14, amp=4, k=4, ph=5.1, H=13, s=0.7, seed=25),
    dict(c=-1.0, kappa=2.0, b0=15, amp=4, k=3, ph=2.9, H=12, s=0.6, seed=26),
]
for rb in RIBBONS:
    rb["wave"] = periodic_noise(6, 4, 14, rb["seed"])
    rb["rays"] = periodic_noise(24, 30, 160, rb["seed"] + 100)
    rb["fold"] = periodic_noise(5, 1, 5, rb["seed"] + 200)

AURORA_COLORS = [
    (-0.05, (150, 255, 170)),
    (0.0, (130, 255, 140)),
    (0.2, (70, 240, 95)),
    (0.42, (55, 200, 120)),
    (0.62, (95, 110, 210)),
    (0.82, (165, 80, 215)),
    (1.2, (215, 95, 190)),
]


def aurora(az, el):
    """returns colour contribution (N,3) and intensity (N,)"""
    col = np.zeros(az.shape + (3,))
    inten = np.zeros(az.shape)
    for rb in RIBBONS:
        env = np.exp(rb["kappa"] * (np.cos(az - rb["c"]) - 1))
        env = np.clip(env * 1.15 - 0.08, 0, 1)
        base = rb["b0"] + rb["amp"] * np.sin(rb["k"] * az + rb["ph"]) + 3.5 * rb["wave"](az)
        H = rb["H"] * (0.8 + 0.35 * (rb["fold"](az) + 0.5))
        t = (el - base) / H
        lower = np.exp(-((np.minimum(t, 0) * H) / 1.3) ** 2)
        upper = np.exp(-np.maximum(t, 0) * 2.0) * (1 - smoothstep(0.75, 1.35, t))
        prof = np.where(t < 0, lower, upper)
        rays = 0.5 + 0.5 * np.clip(rb["rays"](az) * 2.2 + 0.25, -1, 1)
        rays = 0.35 + 0.65 * rays
        # bright lower edge
        edge = np.exp(-((t - 0.02) / 0.06) ** 2) * 0.6
        I = env * rb["s"] * (prof * rays + edge * rays)
        c = lerp_stops(t, AURORA_COLORS)
        col += c * I[..., None]
        inten += I
        # soft glow around the curtain
        glow = env * rb["s"] * 0.08 * np.exp(-((el - base - H * 0.25) / (H * 0.9)) ** 2)
        col += np.array([60, 190, 130]) * glow[..., None]
        inten += glow * 0.5
    return col / 255.0, inten


SKY_STOPS = [
    (0, (236, 172, 170)),
    (2.5, (214, 158, 186)),
    (7, (150, 125, 190)),
    (15, (82, 88, 160)),
    (30, (38, 52, 112)),
    (55, (20, 30, 74)),
    (90, (11, 17, 46)),
]
GROUND_STOPS = [
    (-90, (92, 104, 156)),
    (-30, (128, 140, 190)),
    (-8, (170, 180, 222)),
    (-1.5, (200, 205, 238)),
    (0, (210, 200, 230)),
]


def shade(d):
    """d: (N,3) unit directions -> (N,3) colour 0..1 (no stars), aurora intensity"""
    x, y, z = d[:, 0], d[:, 1], d[:, 2]
    el = np.degrees(np.arcsin(np.clip(y, -1, 1)))
    az = np.arctan2(x, z)

    sky = lerp_stops(el, SKY_STOPS) / 255.0
    # warmer horizon on one side (sunset leftover), cooler on the other
    warm = 0.5 + 0.5 * np.cos(az - 2.6)
    hz = np.exp(-np.maximum(el, 0) / 9.0)
    sky = sky + (hz * (warm - 0.5) * 0.12)[:, None] * np.array([1.0, 0.45, 0.2])

    ground = lerp_stops(el, GROUND_STOPS) / 255.0
    col = np.where((el >= 0)[:, None], sky, ground)

    a_col, a_int = aurora(az, el)
    sky_mask = smoothstep(-0.5, 2.0, el)
    a_col = 1 - np.exp(-a_col * 0.75)  # soft tone map, no white blow-out
    # keep the aurora off the Up face (it starts at 35.26 deg), so the Up image's rotation never matters
    a_col = a_col * (1 - smoothstep(24.0, 34.5, el))[:, None]
    col = col + a_col * sky_mask[:, None]

    # far mountains
    fh = lookup(far_h, az)
    fs = lookup(far_slope, az)
    in_far = (el < fh) & (el > -2.0)
    tf = np.clip(el / np.maximum(fh, 1e-3), 0, 1)
    lit = np.clip(0.5 + fs * 900, 0, 1)
    far_snow = (np.array([232, 200, 222]) * lit[:, None] + np.array([150, 150, 205]) * (1 - lit[:, None])) / 255.0
    far_base = np.array([150, 148, 200]) / 255.0
    far_col = far_base + (far_snow - far_base) * (tf ** 1.5)[:, None]
    far_col = far_col * 0.92 + col * 0.08
    col = np.where(in_far[:, None], far_col, col)

    # near ridge with pines
    nh = lookup(near_total, az)
    nt = lookup(trees, az)
    ns = lookup(near_slope, az)
    in_near = el < nh
    tn = np.clip(el / np.maximum(nh, 1e-3), 0, 1)
    is_tree = nt > lookup(near_h, az) + 0.0
    lit_n = np.clip(0.5 + ns * 900, 0, 1)
    near_snow = (np.array([236, 236, 250]) * lit_n[:, None] + np.array([168, 178, 222]) * (1 - lit_n[:, None])) / 255.0
    near_base = np.array([190, 196, 232]) / 255.0
    near_col = near_base + (near_snow - near_base) * (tn ** 1.2)[:, None]
    near_col = np.where((el < 0)[:, None], ground, near_col)
    tree_col = np.array([34, 66, 72]) / 255.0
    above_ridge = el > lookup(near_h, az)
    near_col = np.where((is_tree & above_ridge)[:, None], tree_col, near_col)
    col = np.where(in_near[:, None], near_col, col)

    return col, a_int, el


FACES = {
    # name: (forward, right, up) in Roblox world axes
    "Ft": ((0, 0, -1), (1, 0, 0), (0, 1, 0)),
    "Bk": ((0, 0, 1), (-1, 0, 0), (0, 1, 0)),
    "Lf": ((-1, 0, 0), (0, 0, -1), (0, 1, 0)),
    "Rt": ((1, 0, 0), (0, 0, 1), (0, 1, 0)),
    "Up": ((0, 1, 0), (1, 0, 0), (0, 0, 1)),
    "Dn": ((0, -1, 0), (1, 0, 0), (0, 0, -1)),
}


def face_dirs(name, res):
    f, r, u = (np.array(v, dtype=np.float64) for v in FACES[name])
    s = (np.arange(res) + 0.5) / res * 2 - 1
    uu, vv = np.meshgrid(s, -s)  # row 0 = top
    d = f[None, None, :] + uu[..., None] * r + vv[..., None] * u
    d /= np.linalg.norm(d, axis=-1, keepdims=True)
    return d.reshape(-1, 3)


def add_stars(img, el, a_int, res, seed):
    r = np.random.default_rng(seed)
    n = 2600
    px = r.integers(0, res, n)
    py = r.integers(0, res, n)
    b = r.exponential(0.25, n).clip(0, 1.6)
    tint = r.choice(np.array([[1, 1, 1], [0.8, 0.9, 1], [1, 0.95, 0.85], [0.9, 0.85, 1]]), n)
    elg = el.reshape(res, res)
    ag = a_int.reshape(res, res)
    for i in range(n):
        e = elg[py[i], px[i]]
        if e < 6:
            continue
        fade = smoothstep(6, 22, e) * (1 - min(ag[py[i], px[i]], 1) * 0.75)
        v = b[i] * fade
        if v < 0.04:
            continue
        c = tint[i] * v
        img[py[i], px[i]] += c
        if b[i] > 0.7:  # bigger star with a small cross
            for dx, dy, w in ((1, 0, 0.4), (-1, 0, 0.4), (0, 1, 0.4), (0, -1, 0.4), (2, 0, 0.12), (-2, 0, 0.12), (0, 2, 0.12), (0, -2, 0.12)):
                xx, yy = px[i] + dx, py[i] + dy
                if 0 <= xx < res and 0 <= yy < res:
                    img[yy, xx] += c * w
        elif b[i] > 0.35:
            for dx, dy in ((1, 0), (0, 1), (1, 1)):
                xx, yy = px[i] + dx, py[i] + dy
                if 0 <= xx < res and 0 <= yy < res:
                    img[yy, xx] += c * 0.35


def to_img(arr):
    return Image.fromarray((np.clip(arr, 0, 1) ** (1 / 1.0) * 255 + 0.5).astype(np.uint8))


def main():
    for i, name in enumerate(FACES):
        d = face_dirs(name, RES)
        col, a_int, el = shade(d)
        img = col.reshape(RES, RES, 3)
        if name != "Dn":
            add_stars(img, el, a_int, RES, 100 + i)
        im = to_img(img)
        if name == "Up":
            for rot in (0, 90, 180, 270):
                im.rotate(rot).save(os.path.join(HERE, f"Sky_Aurora_Up_r{rot}.png"))
        else:
            im.save(os.path.join(HERE, f"Sky_Aurora_{name}.png"))
        print("face", name)

    # equirect preview
    W, Hh = 2048, 512
    az = (np.arange(W) + 0.5) / W * TAU - math.pi
    el = np.radians(np.linspace(70, -15, Hh))
    AZ, EL = np.meshgrid(az, el)
    d = np.stack([np.cos(EL) * np.sin(AZ), np.sin(EL), np.cos(EL) * np.cos(AZ)], -1).reshape(-1, 3)
    col, _, _ = shade(d)
    to_img(col.reshape(Hh, W, 3)).save(os.path.join(HERE, "Preview_Panorama.png"))
    print("preview done")


if __name__ == "__main__":
    main()
