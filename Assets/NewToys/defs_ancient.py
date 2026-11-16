# New Ancient toys (roster 192-196). Front = Blender -Y. Sizes are auto-scaled by build_new_toys.py.
R_ = "Ancient"


@toy("GoldenMechTitan", "Golden Mech Titan", R_, {"Gold": (255, 195, 40), "GoldDark": (200, 140, 30), "White": (250, 248, 240),
     "Dark": (45, 40, 50), "Core": (255, 60, 90), "Eyes": (80, 230, 255), "Wings": (255, 225, 120), "Base": (50, 45, 60)},
     neon=("Core", "Eyes"))
def b_goldenmechtitan():
    cyl("Base", (0, 0, 0.12), 1.6, 0.24, segs=8)
    torus("GoldDark", (0, 0, 0.26), 1.45, 0.05, seg=16, ring=3)
    for s in (1, -1):
        box("GoldDark", (s * 0.42, -0.1, 0.42), (0.55, 0.85, 0.36), bev=0.08)
        box("Dark", (s * 0.42, 0, 0.85), (0.32, 0.32, 0.55), bev=0.05)
        box("Gold", (s * 0.42, -0.05, 1.3), (0.48, 0.5, 0.6), bev=0.1)
        box("White", (s * 0.42, -0.31, 1.3), (0.28, 0.04, 0.35), bev=0)
    box("Dark", (0, 0, 1.75), (0.95, 0.6, 0.35), bev=0.06)
    box("Gold", (0, 0, 2.4), (1.5, 1.0, 1.0), bev=0.18)
    box("White", (0, -0.48, 2.45), (0.9, 0.08, 0.6), bev=0.06)
    sph("Core", (0, -0.54, 2.45), 0.2)
    for s in (1, -1):
        blob("Gold", (s * 0.98, 0, 2.75), (0.42, 0.5, 0.35), subdiv=1)
        cyl("GoldDark", (s * 0.98, 0, 3.15), 0.12, 0.4, segs=6, r2=0.0)
        box("Dark", (s * 1.0, 0, 2.25), (0.28, 0.28, 0.55), bev=0.05)
        box("Gold", (s * 1.0, -0.1, 1.75), (0.42, 0.55, 0.55), bev=0.08)
        rod("White", (s * 1.0, -0.4, 1.7), (s * 1.0, -1.1, 1.7), 0.09, segs=8)
        for k in range(3):
            prism("Wings", [(0, 0), (0.25, 0.0), (1.0 - k * 0.15, 1.3 - k * 0.3), (0.85 - k * 0.15, 1.35 - k * 0.3)], -0.03, 0.03,
                  c=(s * 0.4, 0.55, 2.4 - k * 0.2), rot=(0, 0, -s * (60 + k * 15)))
    box("Dark", (0, 0, 3.0), (0.3, 0.3, 0.2), bev=0)
    box("Gold", (0, -0.02, 3.35), (0.6, 0.55, 0.5), bev=0.12)
    box("Dark", (0, -0.3, 3.35), (0.45, 0.04, 0.16), bev=0)
    for s in (1, -1):
        box("Eyes", (s * 0.12, -0.33, 3.35), (0.13, 0.03, 0.08), bev=0)
    for k in range(5):
        a = math.radians(-50 + k * 25)
        rod("GoldDark", (0, 0, 3.55), (math.sin(a) * 0.35, 0.05, 3.55 + math.cos(a) * 0.4), 0.04, segs=4, r2=0.01)


@toy("LuckyBlock", "Lucky Block", R_, {"Block": (255, 195, 30), "Edge": (235, 120, 20), "Marks": (255, 250, 225),
     "Studs": (255, 225, 90), "Pedestal": (45, 35, 70), "Gold": (255, 205, 60), "Ring": (255, 220, 90), "Sparkles": (255, 245, 170)},
     neon=("Marks", "Ring", "Sparkles"))
def b_luckyblock():
    # pedestal
    cyl("Pedestal", (0, 0, 0.18), 1.45, 0.36, segs=8)
    cyl("Gold", (0, 0, 0.4), 1.3, 0.08, segs=8)
    cyl("Pedestal", (0, 0, 0.55), 1.0, 0.22, segs=8, r2=0.85)
    torus("Ring", (0, 0, 0.72), 0.9, 0.06, seg=24, ring=4)
    # floating block, a little tilted
    S, cz = 2.1, 2.05
    rot = (0, 0, 12)
    box("Block", (0, 0, cz), (S, S, S), rot, bev=0.12)
    h = S / 2
    ca, sa = math.cos(math.radians(12)), math.sin(math.radians(12))
    def R(x, y, z):
        return (x * ca - y * sa, x * sa + y * ca, z)
    # orange edge frame
    for a in (-1, 1):
        for b in (-1, 1):
            box("Edge", R(a * h, b * h, cz), (0.22, 0.22, S + 0.06), rot, bev=0.04)
            box("Edge", R(a * h, 0, cz + b * h), (0.22, S + 0.06, 0.22), rot, bev=0.04)
            box("Edge", R(0, a * h, cz + b * h), (S + 0.06, 0.22, 0.22), rot, bev=0.04)
            sph("Studs", R(a * h, b * h, cz + h), 0.16, subdiv=1)
            sph("Studs", R(a * h, b * h, cz - h), 0.16, subdiv=1)
    # a "?" on the 4 sides and the top
    Q = [(-0.32, 0.38), (-0.2, 0.55), (0.2, 0.55), (0.34, 0.38), (0.32, 0.12), (0.0, -0.08), (0.0, -0.3)]
    faces = [((1, 0, 0), (0, 0, 1), (0, -1, 0)), ((0, 1, 0), (0, 0, 1), (1, 0, 0)), ((-1, 0, 0), (0, 0, 1), (0, 1, 0)),
             ((0, -1, 0), (0, 0, 1), (-1, 0, 0)), ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    for u, v, n in faces:
        def P(a, b):
            x = u[0] * a + v[0] * b + n[0] * (h + 0.03)
            y = u[1] * a + v[1] * b + n[1] * (h + 0.03)
            z = u[2] * a + v[2] * b + n[2] * (h + 0.03)
            return R(x, y, cz + z)
        for i in range(len(Q) - 1):
            bar("Marks", P(*Q[i]), P(*Q[i + 1]), 0.17, 0.17)
        sph("Marks", P(0, -0.58), 0.12, subdiv=1)
    # sparkles around
    for k in range(8):
        a = math.radians(k * 45 + 20)
        sph("Sparkles", (1.6 * math.cos(a), 1.6 * math.sin(a), 1.2 + (k % 4) * 0.55), 0.07, subdiv=1)
    for p in ((1.25, -0.9, 3.4), (-1.3, 0.6, 3.2), (0.2, -1.2, 3.6)):
        star("Gold", p, 0.22, 0.09, 0.07)


@toy("IceCrown", "Ice Crown", R_, {"Ice": (185, 225, 255), "IceDeep": (120, 185, 250), "Frost": (240, 250, 255),
     "Gems": (90, 230, 255), "Gem2": (180, 130, 255), "Flake": (225, 245, 255), "Snow": (250, 252, 255), "Stand": (150, 200, 245)},
     neon=("Gems", "Gem2", "Flake"), ice=("Ice", "IceDeep", "Stand"), smooth=("Snow",))
def b_icecrown():
    # snowy mound with a frosted ice stand
    blob("Snow", (0, 0, 0.15), (1.6, 1.6, 0.25), subdiv=2)
    cyl("Stand", (0, 0, 0.55), 0.95, 0.6, segs=6, r2=0.75)
    cyl("Frost", (0, 0, 0.88), 1.05, 0.08, segs=6)
    for k in range(6):
        a = math.radians(k * 60 + 30)
        cyl("IceDeep", (1.25 * math.cos(a), 1.25 * math.sin(a), 0.45), 0.13, 0.5 + 0.15 * (k % 2), segs=5, r2=0.0)
    # crown band of ice (slightly flared)
    z0 = 0.92
    cyl("Ice", (0, 0, z0 + 0.35), 0.85, 0.7, segs=16, r2=0.95)
    torus("Frost", (0, 0, z0 + 0.03), 0.85, 0.07, seg=20, ring=4)
    torus("Frost", (0, 0, z0 + 0.7), 0.95, 0.07, seg=20, ring=4)
    # jagged ice spikes around the rim, leaning out
    N = 10
    for k in range(N):
        a = math.radians(k * 360 / N)
        hgt = (1.5 if k % 2 == 0 else 0.95) + (0.25 if k == 7 else 0)
        base = (0.88 * math.cos(a), 0.88 * math.sin(a), z0 + 0.7)
        tip = (1.15 * math.cos(a), 1.15 * math.sin(a), z0 + 0.7 + hgt)
        rod("Ice" if k % 2 == 0 else "IceDeep", base, tip, 0.22 if k % 2 == 0 else 0.17, segs=5, r2=0.01)
        sph("Gems" if k % 2 == 0 else "Gem2", (0.97 * math.cos(a), 0.97 * math.sin(a), z0 + 0.38), 0.09, subdiv=1)
        # little icicles hanging under the band
        cyl("Ice", (0.9 * math.cos(a + 0.3), 0.9 * math.sin(a + 0.3), z0 - 0.05), 0.06, 0.25, segs=4, r2=0.0, rot=(180, 0, 0))
    # tall centre crystal + big snowflake emblem on the front
    cyl("IceDeep", (0, 0, z0 + 1.2), 0.3, 1.0, segs=6, r2=0.25)
    cyl("Ice", (0, 0, z0 + 2.0), 0.25, 0.7, segs=6, r2=0.0)
    sph("Gem2", (0, 0, z0 + 1.75), 0.14, subdiv=1)
    c = (0, -0.98, z0 + 0.4)
    for k in range(3):
        box("Flake", c, (0.55, 0.05, 0.07), (0, k * 60, 0), bev=0)
    for k in range(6):
        a = math.radians(k * 60)
        for s in (1, -1):
            p0 = (c[0] + 0.16 * math.cos(a), c[1], c[2] + 0.16 * math.sin(a))
            p1 = (p0[0] + 0.1 * math.cos(a + s * 0.8), c[1], p0[2] + 0.1 * math.sin(a + s * 0.8))
            bar("Flake", p0, p1, 0.04, 0.04)
    sph("Gems", (c[0], c[1] - 0.03, c[2]), 0.07, subdiv=1)


@toy("CrystalPhoenix", "Crystal Phoenix", R_, {"Crystal": (255, 170, 230), "CrystalDeep": (220, 90, 200), "Gold": (255, 205, 60),
     "Eyes": (255, 250, 200), "Flame": (255, 120, 220), "Base": (50, 40, 80)}, neon=("Eyes", "Flame"))
def b_crystalphoenix():
    cyl("Base", (0, 0, 0.15), 1.2, 0.3, segs=8)
    torus("Gold", (0, 0, 0.32), 1.05, 0.05, seg=16, ring=3)
    for k in range(6):
        a = math.radians(k * 60)
        cyl("CrystalDeep", (0.85 * math.cos(a), 0.85 * math.sin(a), 0.55), 0.12, 0.45, segs=5, r2=0.0)
    rod("Gold", (0, 0, 0.3), (0, 0.1, 1.0), 0.08)
    blob("Crystal", (0, 0.1, 1.5), (0.4, 0.35, 0.6), subdiv=1)
    blob("Crystal", (0, -0.05, 2.25), (0.25, 0.25, 0.28), subdiv=1)
    cyl("Gold", (0, -0.35, 2.2), 0.08, 0.25, axis='Y', segs=5, r2=0.0)
    for s in (1, -1):
        sph("Eyes", (s * 0.12, -0.2, 2.32), 0.04, subdiv=1)
        for k in range(4):
            pts = [(s * 0.3, 0.15, 1.7 - k * 0.12), (s * (0.9 + k * 0.15), 0.25, 2.3 - k * 0.15),
                   (s * (1.5 + k * 0.1), 0.35, 2.9 - k * 0.4)]
            rod("Crystal" if k % 2 else "CrystalDeep", pts[0], pts[1], 0.12, segs=5)
            rod("Crystal" if k % 2 else "CrystalDeep", pts[1], pts[2], 0.12, segs=5, r2=0.02)
    for k in range(5):
        a = math.radians(-40 + k * 20)
        rod("Flame", (0, 0.4, 1.2), (math.sin(a) * 0.6, 1.2, 0.5 + abs(k - 2) * 0.1), 0.1, segs=5, r2=0.02)
    for k in range(3):
        rod("Flame", (0, 0, 2.45), ((k - 1) * 0.15, 0.1, 2.85), 0.05, segs=5, r2=0.01)


@toy("InfinityToyBox", "Infinity Toy Box", R_, {"Box": (150, 60, 200), "Gold": (255, 200, 50), "Inside": (40, 20, 60),
     "Glow": (255, 230, 140), "Infinity": (90, 230, 255), "Ball": (230, 50, 60), "Duck": (255, 215, 40), "Block": (60, 140, 240),
     "Bear": (180, 120, 70), "Star": (255, 240, 120)}, neon=("Glow", "Infinity", "Star"), smooth=("Ball", "Duck", "Bear"))
def b_infinitytoybox():
    box("Box", (0, 0, 0.75), (2.8, 1.9, 1.3), bev=0.08)
    box("Inside", (0, 0, 1.38), (2.6, 1.7, 0.05), bev=0)
    for s in (1, -1):
        box("Gold", (s * 1.41, 0, 0.75), (0.06, 1.95, 1.35), bev=0)
        box("Gold", (0, s * 0.96, 0.75), (2.85, 0.06, 0.2), bev=0)
    box("Gold", (0, -0.96, 1.38), (2.85, 0.08, 0.12), bev=0)
    box("Box", (0, 1.15, 2.1), (2.8, 0.18, 1.3), (-12, 0, 0), bev=0.06)
    box("Gold", (0, 1.06, 2.1), (2.6, 0.04, 1.1), (-12, 0, 0), bev=0)
    for k in range(2):
        torus("Infinity", ((k - 0.5) * 0.5, 0.98, 2.15), 0.24, 0.06, rot=(78, 0, 0), seg=16, ring=4)
    box("Gold", (0, -0.98, 1.05), (0.3, 0.06, 0.35), bev=0.03)
    for k in range(6):
        a = math.radians(k * 60)
        rod("Glow", (0.4 * math.cos(a), 0.3 * math.sin(a), 1.4), (1.0 * math.cos(a), 0.7 * math.sin(a), 2.8), 0.06, segs=5, r2=0.0)
    sph("Ball", (-0.75, -0.2, 1.75), 0.38)
    blob("Duck", (0.6, -0.35, 1.65), (0.35, 0.3, 0.28), subdiv=2)
    sph("Duck", (0.75, -0.55, 2.0), 0.2)
    cyl("Ball", (0.75, -0.78, 1.97), 0.07, 0.15, axis='Y', segs=6, r2=0.02)
    box("Block", (0.1, 0.35, 1.75), (0.55, 0.55, 0.55), (10, 20, 15), bev=0.06)
    sph("Bear", (-0.15, -0.35, 1.8), 0.3)
    sph("Bear", (-0.15, -0.38, 2.25), 0.22)
    for s in (1, -1):
        sph("Bear", (-0.15 + s * 0.17, -0.38, 2.45), 0.08, subdiv=1)
    for p in ((-1.0, -0.4, 2.6), (1.1, 0.0, 2.7), (0.2, -0.6, 3.0)):
        star("Star", p, 0.2, 0.08, 0.06)
