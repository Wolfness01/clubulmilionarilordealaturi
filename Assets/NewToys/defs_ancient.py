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


@toy("PharaohSarcophagus", "Pharaoh Sarcophagus Toy", R_, {"Gold": (255, 200, 50), "Blue": (40, 70, 170), "Face": (210, 160, 90),
     "Eyes": (30, 30, 40), "Gems": (60, 210, 230), "Red": (200, 50, 50), "Sand": (230, 200, 140), "Stone": (200, 175, 120)},
     neon=("Gems",))
def b_pharaohsarcophagus():
    box("Sand", (0, 0.1, 0.08), (3.0, 2.2, 0.16), bev=0.05)
    for p, s in (((-1.05, 0.5, 0.16), 0.75), ((1.1, 0.6, 0.16), 0.55)):
        cyl("Stone", (p[0], p[1], p[2] + s * 0.5), s, s, segs=4, r2=0.0, rot=(0, 0, 45))
    # upright coffin shape (front face toward -Y)
    prof = [(-0.45, 0.2), (0.45, 0.2), (0.6, 1.9), (0.55, 2.4), (0.4, 2.9), (0, 3.15), (-0.4, 2.9), (-0.55, 2.4), (-0.6, 1.9)]
    prism("Gold", [(x, z) for x, z in prof], -0.25, 0.3, rot=(0, 0, 90))
    # headdress stripes
    for i in range(6):
        z = 2.3 + i * 0.12
        w = 0.55 - abs(i - 2.5) * 0.04
        box("Blue" if i % 2 == 0 else "Gold", (0, -0.27, z), (w * 2, 0.04, 0.08), bev=0)
    blob("Face", (0, -0.3, 2.6), (0.22, 0.08, 0.26), subdiv=2)
    for s in (1, -1):
        box("Eyes", (s * 0.09, -0.38, 2.66), (0.1, 0.02, 0.04), bev=0)
        box("Blue", (s * 0.45, -0.27, 2.2), (0.18, 0.04, 0.6), bev=0)
    box("Blue", (0, -0.36, 2.25), (0.08, 0.03, 0.25), bev=0)
    # crossed arms with crook and flail
    for s in (1, -1):
        bar("Gold", (s * 0.4, -0.32, 1.85), (-s * 0.15, -0.35, 1.6), 0.13, 0.08)
    rod("Blue", (-0.2, -0.42, 2.15), (0.25, -0.42, 1.3), 0.04, segs=6)
    rod("Gold", (0.2, -0.42, 2.15), (-0.25, -0.42, 1.3), 0.04, segs=6)
    for i in range(5):
        z = 0.55 + i * 0.22
        box("Blue" if i % 2 == 0 else "Red", (0, -0.27, z), (0.9 - i * 0.02 + 0.2, 0.03, 0.1), bev=0)
    sph("Gems", (0, -0.3, 1.25), 0.1, subdiv=1)
    blob("Gold", (0, -0.28, 3.0), (0.08, 0.05, 0.12), subdiv=1)


@toy("FrostKingCrown", "Frost King Crown", R_, {"Crown": (200, 225, 255), "Ice": (140, 200, 255), "Gems": (90, 230, 255),
     "Gem2": (200, 120, 255), "Pillow": (60, 40, 140), "Tassels": (255, 205, 60), "Pedestal": (230, 235, 245), "Fur": (250, 252, 255)},
     neon=("Gems", "Gem2"), smooth=("Pillow", "Fur"))
def b_frostkingcrown():
    cyl("Pedestal", (0, 0, 0.5), 0.75, 1.0, segs=8, r2=0.55)
    cyl("Pedestal", (0, 0, 1.05), 0.85, 0.12, segs=8)
    blob("Pillow", (0, 0, 1.3), (1.0, 1.0, 0.25), subdiv=2)
    for sx in (1, -1):
        for sy in (1, -1):
            sph("Tassels", (sx * 0.85, sy * 0.85, 1.15), 0.1, subdiv=1)
    torus("Fur", (0, 0, 1.6), 0.62, 0.14, seg=20, ring=6)
    cyl("Crown", (0, 0, 1.95), 0.62, 0.55, segs=20)
    for k in range(8):
        a = math.radians(k * 45)
        x, y = 0.6 * math.cos(a), 0.6 * math.sin(a)
        h = 0.9 if k % 2 == 0 else 0.6
        cyl("Ice", (x, y, 2.2 + h / 2), 0.13, h, segs=5, r2=0.0)
        sph("Gems" if k % 2 == 0 else "Gem2", (x * 1.04, y * 1.04, 1.95), 0.09, subdiv=1)
    cyl("Ice", (0, 0, 2.65), 0.15, 1.2, segs=6, r2=0.0)
    sph("Gem2", (0, 0, 3.3), 0.15, subdiv=1)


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
