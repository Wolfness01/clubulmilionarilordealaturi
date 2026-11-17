"""Textures for the cosmic sky over the last plots (issue 84, 2026-11-17).

Run:  python make_cosmic_sky.py
Writes T_Cosmic_*.png next to this script (+ _Preview.png, a contact sheet on a dark background).
Everything is drawn procedurally with numpy (3D value noise, so polar textures have no seams).
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
RNG = np.random.default_rng(1717)

# ---------------------------------------------------------------- noise
_PERM = RNG.permutation(256).astype(np.int64)
_PERM = np.concatenate([_PERM, _PERM])
_VALS = RNG.random(256)


def _fade(t):
    return t * t * (3 - 2 * t)


def vnoise3(x, y, z, seed=0):
    x = x + seed * 17.13
    y = y + seed * 31.71
    xi, yi, zi = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64), np.floor(z).astype(np.int64)
    xf, yf, zf = x - xi, y - yi, z - zi
    u, v, w = _fade(xf), _fade(yf), _fade(zf)

    def h(a, b, c):
        return _VALS[_PERM[(_PERM[(_PERM[a & 255] + b) & 255] + c) & 255] & 255]

    out = 0
    for dx in (0, 1):
        wx = u if dx else 1 - u
        for dy in (0, 1):
            wy = v if dy else 1 - v
            for dz in (0, 1):
                wz = w if dz else 1 - w
                out = out + h(xi + dx, yi + dy, zi + dz) * wx * wy * wz
    return out


def fbm3(x, y, z, octaves=5, seed=0, lac=2.0, gain=0.5):
    total, amp, norm = 0.0, 1.0, 0.0
    for o in range(octaves):
        total = total + vnoise3(x, y, z, seed + o * 7) * amp
        norm += amp
        x, y, z = x * lac, y * lac, z * lac
        amp *= gain
    return total / norm


def grid(n, m=None):
    m = m or n
    ys, xs = np.mgrid[0:m, 0:n]
    x = (xs + 0.5) / n * 2 - 1
    y = (ys + 0.5) / m * 2 - 1
    return x, y


def smoothstep(e0, e1, v):
    t = np.clip((v - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def ramp(t, stops):
    """stops: list of (pos, (r,g,b)); t array -> (..., 3) float 0-255"""
    t = np.clip(t, 0, 1)
    out = np.zeros(t.shape + (3,))
    for c in range(3):
        out[..., c] = np.interp(t, [s[0] for s in stops], [s[1][c] for s in stops])
    return out


def save(name, rgb, alpha):
    a = np.clip(alpha, 0, 1)
    img = np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8)
    path = os.path.join(HERE, name)
    Image.fromarray(img, "RGBA").save(path)
    print("wrote", name, img.shape)
    return path


# ---------------------------------------------------------------- black hole
def accretion_disk(n=1024):
    x, y = grid(n)
    r = np.hypot(x, y) + 1e-6
    th = np.arctan2(y, x)
    rin, rout = 0.27, 0.985
    t = (r - rin) / (rout - rin)
    phi = th + 2.4 * np.log(r)
    streak = fbm3(r * 22, np.cos(phi) * 2.2, np.sin(phi) * 2.2, octaves=5, seed=3)
    clumps = fbm3(np.cos(phi) * 5 + 9, np.sin(phi) * 5, r * 6, octaves=3, seed=11)
    b = (1 - np.clip(t, 0, 1)) ** 1.25 * (0.35 + 1.15 * streak) * (0.75 + 0.5 * clumps)
    b = b + 1.3 * np.exp(-((r - rin) / 0.035) ** 2)
    col = ramp(t, [(0, (255, 252, 240)), (0.12, (255, 222, 150)), (0.35, (255, 150, 55)),
                   (0.65, (235, 70, 70)), (1.0, (150, 40, 150))])
    col = col * np.clip(0.55 + 0.6 * b, 0, 1.25)[..., None]
    alpha = np.clip(b * 1.05, 0, 1) * smoothstep(rin - 0.02, rin + 0.01, r) * (1 - smoothstep(0.86, rout, r))
    return save("T_Cosmic_AccretionDisk.png", col, alpha)


def photon_ring(n=1024):
    x, y = grid(n)
    r = np.hypot(x, y) + 1e-6
    th = np.arctan2(y, x)
    R0 = 0.42
    d = r - R0
    i = 1.0 * np.exp(-(d / 0.013) ** 2) + 0.55 * np.exp(-(d / 0.05) ** 2)
    i = i + np.where(d > 0, 0.32 * np.exp(-(d / 0.2) ** 2), 0)
    beam = 1 + 0.35 * np.cos(th - np.pi)  # brighter on one side (Doppler)
    i = i * beam
    i = i * smoothstep(R0 - 0.05, R0 - 0.015, r)
    col = ramp(np.clip(1 - i, 0, 1), [(0, (255, 250, 235)), (0.45, (255, 200, 110)), (1, (255, 120, 50))])
    return save("T_Cosmic_PhotonRing.png", col, np.clip(i, 0, 1) * (1 - smoothstep(0.9, 1.0, r)))


# ---------------------------------------------------------------- galaxy
def galaxy(n=1024):
    x, y = grid(n)
    r = np.hypot(x, y) + 1e-6
    th = np.arctan2(y, x)
    pitch = 0.33
    a = np.log(r / 0.05) / np.tan(pitch)
    w = 0.5 + 0.45 * r
    dens = 0
    dust = 0
    for k in range(2):
        dd = np.angle(np.exp(1j * (th - a - k * np.pi)))
        dens = dens + np.exp(-dd ** 2 / (2 * w ** 2))
        dl = np.angle(np.exp(1j * (th - a - k * np.pi + 0.38)))
        dust = dust + np.exp(-dl ** 2 / (2 * 0.11 ** 2))
    env = np.exp(-r / 0.42) * (1 - smoothstep(0.72, 1.0, r))
    noise = fbm3(x * 6, y * 6, 1.5, octaves=5, seed=21)
    haze = 0.35 * np.exp(-r / 0.35) * (1 - smoothstep(0.6, 1.0, r))
    arms = env * dens * (0.55 + 1.0 * noise) * (1 - 0.5 * dust * smoothstep(0.08, 0.2, r))
    core = 1.6 * np.exp(-(r / 0.065) ** 2) + 0.6 * np.exp(-(r / 0.2) ** 2)
    I = arms * 3.4 + core + haze
    armcol = ramp(r, [(0, (210, 190, 255)), (0.4, (140, 150, 255)), (1, (110, 90, 230))])
    corecol = np.array([255, 236, 200], float)
    m = np.clip(core * 1.2, 0, 1)[..., None]
    col = armcol * (1 - m) + corecol * m
    # pink star-forming knots along the arms
    for _ in range(70):
        rr = RNG.uniform(0.12, 0.75)
        k = RNG.integers(0, 2)
        ang = np.log(rr / 0.05) / np.tan(pitch) + k * np.pi + RNG.normal(0, 0.25)
        px, py = rr * np.cos(ang), rr * np.sin(ang)
        s = RNG.uniform(0.006, 0.016)
        g = np.exp(-((x - px) ** 2 + (y - py) ** 2) / (2 * s ** 2))
        pc = np.array([255, 120, 200]) if RNG.random() < 0.6 else np.array([150, 220, 255])
        col = col * (1 - g[..., None] * 0.6) + pc * g[..., None] * 0.6
        I = I + g * 0.5
    alpha = np.clip(I * 1.15, 0, 1) * (1 - smoothstep(0.92, 1.0, r))
    col = col * np.clip(0.5 + 0.7 * I, 0, 1.3)[..., None]
    return save("T_Cosmic_Galaxy.png", col, alpha)


# ---------------------------------------------------------------- nebula clouds
def nebula(name, ca, cb, seed, n=512):
    x, y = grid(n)
    wx = fbm3(x * 2.2, y * 2.2, 0.3, octaves=4, seed=seed)
    wy = fbm3(x * 2.2, y * 2.2, 5.3, octaves=4, seed=seed + 1)
    f = fbm3(x * 2.6 + wx * 1.6, y * 2.6 + wy * 1.6, 2.0, octaves=6, seed=seed + 2)
    r = np.hypot(x, y) + (wx - 0.5) * 0.5
    mask = 1 - smoothstep(0.35, 0.95, r)
    dens = np.clip((f - 0.32) * 2.4, 0, 1) * mask
    mix = fbm3(x * 1.7, y * 1.7, 9.0, octaves=3, seed=seed + 3)
    col = ramp(mix, [(0.25, ca), (0.75, cb)])
    col = col * (0.85 + 0.5 * dens)[..., None]
    return save(name, col, dens ** 0.85 * 0.95)


# ---------------------------------------------------------------- planets
LIGHT = np.array([-0.55, -0.45, 0.70])
LIGHT = LIGHT / np.linalg.norm(LIGHT)


def sphere(x, y, R):
    nx, ny = x / R, y / R
    rr = nx ** 2 + ny ** 2
    inside = rr < 1
    nz = np.sqrt(np.clip(1 - rr, 0, 1))
    lam = np.clip(nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2], 0, 1)
    return nx, ny, nz, inside, lam


def planet(name, surface, atmo, R=0.74, n=512, ring=None):
    x, y = grid(n)
    nx, ny, nz, inside, lam = sphere(x, y, R)
    base = surface(nx, ny, nz)
    shade = 0.1 + 1.0 * lam ** 0.75
    rim = (1 - nz) ** 3 * inside
    col = base * shade[..., None] + np.array(atmo) * (rim * 0.75)[..., None]
    alpha = inside.astype(float) * smoothstep(1.0, 0.985, np.hypot(nx, ny))
    r = np.hypot(x, y)
    glow = np.exp(-np.clip(r - R, 0, None) / 0.05) * (r >= R * 0.985)
    gcol = np.array(atmo, float)
    col = np.where(inside[..., None], col, gcol)
    alpha = np.maximum(alpha, glow * 0.75)
    if ring:
        col, alpha = ring(x, y, R, nx, ny, inside, col, alpha)
    return save(name, col, alpha)


def gas_surface(nx, ny, nz):
    tilt = 0.25
    yy = ny * np.cos(tilt) + nx * np.sin(tilt)
    lat = np.arcsin(np.clip(yy, -1, 1))
    turb = fbm3(nx * 3, ny * 3, nz * 3, octaves=5, seed=41)
    b = 0.5 + 0.5 * np.sin(lat * 15 + turb * 3.2)
    return ramp(b * 0.85 + turb * 0.15, [(0, (150, 70, 35)), (0.35, (225, 135, 60)), (0.6, (250, 215, 160)),
                                          (0.85, (255, 240, 215)), (1, (205, 110, 70))])


def candy_surface(nx, ny, nz):
    tilt = -0.45
    yy = ny * np.cos(tilt) + nx * np.sin(tilt)
    xx = nx * np.cos(tilt) - ny * np.sin(tilt)
    lat = np.arcsin(np.clip(yy, -1, 1))
    lon = np.arctan2(xx, nz)
    s = 0.5 + 0.5 * np.sin(lat * 9 + lon * 2.0)
    s = smoothstep(0.42, 0.58, s)
    red = np.array([220, 30, 55], float)
    white = np.array([255, 246, 246], float)
    col = red * (1 - s[..., None]) + white * s[..., None]
    spec = np.clip(nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2], 0, 1) ** 30
    return col + 120 * spec[..., None]


def ice_surface(nx, ny, nz):
    tilt = -0.32
    yy = ny * np.cos(tilt) + nx * np.sin(tilt)
    lat = np.arcsin(np.clip(yy, -1, 1))
    turb = fbm3(nx * 2.5, ny * 2.5, nz * 2.5, octaves=4, seed=55)
    b = 0.5 + 0.5 * np.sin(lat * 8 + turb * 2.0)
    return ramp(b, [(0, (70, 120, 220)), (0.5, (130, 200, 250)), (1, (220, 245, 255))])


def ice_ring(x, y, R, nx, ny, inside, col, alpha):
    ang = -0.32
    u = x * np.cos(ang) + y * np.sin(ang)
    v = -x * np.sin(ang) + y * np.cos(ang)
    flat = 0.26
    rr = np.hypot(u, v / flat)
    band = (rr > R * 1.28) & (rr < R * 1.95)
    tex = 0.55 + 0.45 * np.sin(rr * 90) * np.sin(rr * 23 + 1.0)
    gap = 1 - 0.85 * np.exp(-((rr - R * 1.62) / 0.012) ** 2)
    ra = band * np.clip(tex, 0, 1) * gap * 0.85 * smoothstep(R * 1.28, R * 1.34, rr) * (1 - smoothstep(R * 1.88, R * 1.95, rr))
    rcol = ramp((rr - R * 1.28) / (R * 0.67), [(0, (200, 230, 255)), (0.5, (160, 190, 250)), (1, (230, 210, 255))])
    front = v > 0  # lower half (image y down) is the near side of the ring
    show = np.where(inside, front, True)
    ra = ra * show
    col = col * (1 - ra[..., None]) + rcol * ra[..., None]
    alpha = np.maximum(alpha, ra)
    return col, alpha


# ---------------------------------------------------------------- the eye
def eye_sclera(n=512):
    x, y = grid(n)
    R = 0.72
    nx, ny, nz, inside, lam = sphere(x, y, R)
    r = np.hypot(nx, ny)
    base = np.array([246, 238, 252], float)
    limb = ramp(r, [(0, (250, 244, 255)), (0.6, (235, 215, 245)), (1, (150, 60, 120))])
    veinsN = fbm3(nx * 4, ny * 4, nz * 4, octaves=5, seed=61)
    veins = np.clip(1 - np.abs(veinsN - 0.5) * 22, 0, 1) * smoothstep(0.42, 0.95, r)
    veins2N = fbm3(nx * 7 + 3, ny * 7, nz * 7, octaves=4, seed=67)
    veins = np.maximum(veins, np.clip(1 - np.abs(veins2N - 0.5) * 30, 0, 1) * smoothstep(0.6, 1.0, r) * 0.8)
    col = limb * (0.55 + 0.5 * lam ** 0.5)[..., None]
    red = np.array([200, 20, 55], float)
    col = col * (1 - veins[..., None] * 0.85) + red * veins[..., None] * 0.85
    _ = base
    rr = np.hypot(x, y)
    glow = np.exp(-np.clip(rr - R, 0, None) / 0.07) * (~inside)
    gcol = np.array([175, 70, 255], float)
    col = np.where(inside[..., None], col, gcol)
    alpha = np.where(inside, smoothstep(1.0, 0.98, r), glow * 0.85)
    return save("T_Cosmic_EyeSclera.png", col, alpha)


def eye_iris(n=512):
    x, y = grid(n)
    r = np.hypot(x, y) + 1e-6
    th = np.arctan2(y, x)
    fib = fbm3(np.cos(th) * 14, np.sin(th) * 14, r * 3, octaves=4, seed=71)
    col = ramp(r, [(0, (40, 255, 120)), (0.3, (120, 255, 90)), (0.55, (255, 215, 40)),
                   (0.8, (255, 90, 30)), (0.9, (90, 10, 40)), (1.0, (20, 0, 20))])
    col = col * (0.55 + 0.75 * fib)[..., None]
    # vertical slit pupil
    half_w = 0.13 * np.sqrt(np.clip(1 - (y / 0.7) ** 2, 0, 1))
    slit = 1 - smoothstep(half_w * 0.75, half_w * 1.05 + 0.005, np.abs(x))
    slit = slit * (np.abs(y) < 0.7)
    halo = np.exp(-(np.clip(np.abs(x) - half_w, 0, None) / 0.06) ** 2) * (np.abs(y) < 0.75) * 0.5
    col = col + np.array([120, 255, 150]) * halo[..., None] * 0.5
    col = col * (1 - slit[..., None])
    spec = np.exp(-(((x + 0.33) ** 2 + (y + 0.36) ** 2) / (2 * 0.05 ** 2)))
    spec2 = np.exp(-(((x - 0.2) ** 2 + (y - 0.3) ** 2) / (2 * 0.025 ** 2))) * 0.6
    col = col + 255 * (spec + spec2)[..., None]
    alpha = 1 - smoothstep(0.95, 0.99, r)
    return save("T_Cosmic_EyeIris.png", col, alpha)


# ---------------------------------------------------------------- portal, rune, pillar
def portal(n=1024):
    x, y = grid(n)
    r = np.hypot(x, y) + 1e-6
    th = np.arctan2(y, x)
    phi = th + 3.6 * np.log(r)
    turb = fbm3(np.cos(phi) * 3, np.sin(phi) * 3, r * 4, octaves=5, seed=81)
    arms = 0.5 + 0.5 * np.sin(phi * 3 + turb * 3)
    col = ramp(arms * 0.7 + r * 0.3, [(0, (25, 0, 60)), (0.35, (120, 40, 230)), (0.6, (200, 90, 255)),
                                      (0.8, (90, 220, 255)), (1, (230, 250, 255))])
    I = (0.25 + 0.95 * arms * turb) * smoothstep(0.05, 0.45, r)
    rim = np.exp(-((r - 0.9) / 0.04) ** 2) * 1.2
    col = col * np.clip(I, 0.15, 1.3)[..., None] + np.array([200, 240, 255]) * rim[..., None]
    alpha = (1 - smoothstep(0.93, 0.99, r)) * np.clip(0.75 + rim, 0, 1)
    return save("T_Cosmic_Portal.png", col, alpha)


def rune(n=512):
    S = 4
    N = n * S
    img = Image.new("L", (N, N), 0)
    d = ImageDraw.Draw(img)
    c = N / 2

    def circ(rf, w):
        rr = rf * N / 2
        d.ellipse([c - rr, c - rr, c + rr, c + rr], outline=255, width=int(w * S))

    circ(0.96, 5)
    circ(0.88, 3)
    circ(0.58, 4)
    circ(0.2, 4)
    # 8-point star
    pts = []
    for k in range(16):
        rf = 0.86 if k % 2 == 0 else 0.36
        a = np.pi * k / 8 - np.pi / 2
        pts.append((c + np.cos(a) * rf * N / 2, c + np.sin(a) * rf * N / 2))
    d.line(pts + [pts[0]], fill=255, width=4 * S, joint="curve")
    # glyph ticks between the outer rings
    for k in range(32):
        a = 2 * np.pi * k / 32
        r1, r2 = 0.89 * N / 2, (0.95 if k % 2 else 0.93) * N / 2
        d.line([(c + np.cos(a) * r1, c + np.sin(a) * r1), (c + np.cos(a) * r2, c + np.sin(a) * r2)], fill=255, width=3 * S)
        if k % 4 == 0:
            rr = 0.73 * N / 2
            px, py = c + np.cos(a + 0.2) * rr, c + np.sin(a + 0.2) * rr
            s = 0.035 * N / 2
            d.ellipse([px - s, py - s, px + s, py + s], outline=255, width=3 * S)
    img = img.resize((n, n), Image.LANCZOS)
    glow = img.filter(ImageFilter.GaussianBlur(6))
    a = np.clip(np.asarray(img, float) / 255 + np.asarray(glow, float) / 255 * 0.8, 0, 1)
    col = np.full(a.shape + (3,), 255.0)
    return save("T_Cosmic_Rune.png", col, a)


def pillar(w=128, h=512):
    x, y = grid(w, h)
    t = (y + 1) / 2
    core = np.exp(-(x / 0.18) ** 2) + 0.5 * np.exp(-(x / 0.55) ** 2)
    streak = fbm3(x * 6, np.cos(2 * np.pi * t) * 1.5, np.sin(2 * np.pi * t) * 1.5, octaves=4, seed=91)
    I = core * (0.5 + 0.8 * streak)
    col = ramp(np.clip(1 - core, 0, 1), [(0, (255, 250, 255)), (0.5, (200, 140, 255)), (1, (120, 80, 255))])
    return save("T_Cosmic_Pillar.png", col, np.clip(I, 0, 1) * (1 - smoothstep(0.85, 1.0, np.abs(x))))


def preview(paths):
    tiles = []
    for p in paths:
        im = Image.open(p).convert("RGBA")
        im.thumbnail((256, 256))
        bg = Image.new("RGBA", (256, 256), (12, 10, 30, 255))
        bg.alpha_composite(im, ((256 - im.width) // 2, (256 - im.height) // 2))
        tiles.append(bg)
    cols = 5
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * 256, rows * 256), (12, 10, 30, 255))
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % cols) * 256, (i // cols) * 256))
    sheet.save(os.path.join(HERE, "_Preview.png"))
    print("wrote _Preview.png")


if __name__ == "__main__":
    out = [
        accretion_disk(),
        photon_ring(),
        galaxy(),
        nebula("T_Cosmic_NebulaPurple.png", (150, 50, 255), (255, 80, 180), 100),
        nebula("T_Cosmic_NebulaTeal.png", (40, 210, 255), (90, 100, 255), 200),
        nebula("T_Cosmic_NebulaWhite.png", (255, 255, 255), (230, 235, 255), 300),
        planet("T_Cosmic_PlanetGas.png", gas_surface, (255, 190, 120)),
        planet("T_Cosmic_PlanetCandy.png", candy_surface, (255, 150, 170)),
        planet("T_Cosmic_PlanetIce.png", ice_surface, (150, 210, 255), R=0.4, n=1024, ring=ice_ring),
        eye_sclera(),
        eye_iris(),
        portal(),
        rune(),
        pillar(),
    ]
    preview(out)
