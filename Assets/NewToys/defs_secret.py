# New Secret toys (roster 167-175). Front = Blender -Y. Sizes are auto-scaled by build_new_toys.py.
R_ = "Secret"


@toy("MysteryBox", "Mystery Box", R_, {"Box": (130, 50, 200), "Ribbon": (255, 205, 40), "Marks": (255, 240, 120),
     "Glow": (255, 230, 120), "Lid": (150, 70, 220), "Stand": (45, 40, 60)}, neon=("Marks", "Glow"))
def b_mysterybox():
    cyl("Stand", (0, 0, 0.1), 1.5, 0.2, segs=6)
    box("Box", (0, 0, 1.05), (1.8, 1.8, 1.7), bev=0.06)
    for s in (1, -1):
        box("Ribbon", (0, s * 0.905, 1.05), (0.3, 0.04, 1.7), bev=0)
        box("Ribbon", (s * 0.905, 0, 1.05), (0.04, 0.3, 1.7), bev=0)
    # question marks on the front and right
    def qmark(c, face):
        pts = [(-0.25, 0.3), (-0.15, 0.45), (0.15, 0.45), (0.27, 0.3), (0.25, 0.1), (0.0, -0.05), (0.0, -0.25)]
        for i in range(len(pts) - 1):
            a, b = pts[i], pts[i + 1]
            if face == 'Y':
                bar("Marks", (c[0] + a[0], c[1], c[2] + a[1]), (c[0] + b[0], c[1], c[2] + b[1]), 0.12)
            else:
                bar("Marks", (c[0], c[1] - a[0], c[2] + a[1]), (c[0], c[1] - b[0], c[2] + b[1]), 0.12)
        if face == 'Y':
            sph("Marks", (c[0], c[1], c[2] - 0.45), 0.08, subdiv=1)
        else:
            sph("Marks", (c[0], c[1], c[2] - 0.45), 0.08, subdiv=1)
    qmark((-0.5, -0.93, 1.1), 'Y')
    qmark((0.93, 0.5, 1.1), 'X')
    box("Lid", (0.1, 0.15, 2.3), (2.0, 2.0, 0.35), (-14, 6, 8), bev=0.06)
    box("Ribbon", (0.1, 0.15, 2.32), (0.32, 2.05, 0.37), (-14, 6, 8), bev=0)
    for s in (1, -1):
        blob("Ribbon", (0.1 + s * 0.3, 0.05, 2.7), (0.32, 0.12, 0.2), rot=(0, s * 25, 0), subdiv=1)
    for k in range(6):
        a = math.radians(k * 60 + 30)
        rod("Glow", (0.3 * math.cos(a), 0.3 * math.sin(a), 1.95), (1.1 * math.cos(a), 1.1 * math.sin(a), 2.6), 0.06, segs=5, r2=0.0)


@toy("ClockTower", "Clock Tower", R_, {"Stone": (210, 190, 160), "Roof": (60, 90, 160), "Face": (250, 245, 230),
     "Hands": (30, 30, 35), "Gold": (255, 200, 50), "Trim": (150, 110, 80), "Bell": (255, 200, 50)})
def b_clocktower():
    box("Trim", (0, 0, 0.12), (1.8, 1.8, 0.24), bev=0.04)
    box("Stone", (0, 0, 0.45), (1.5, 1.5, 0.45), bev=0.03)
    box("Stone", (0, 0, 1.7), (1.1, 1.1, 2.2), bev=0.04)
    box("Trim", (0, 0, 2.85), (1.3, 1.3, 0.14), bev=0.03)
    for a in (0, 90, 180, 270):
        r = math.radians(a)
        dx, dy = math.sin(r), -math.cos(r)
        cyl("Gold", (dx * 0.56, dy * 0.56, 2.25), 0.45, 0.04, axis='Y', segs=20, rot=(0, 0, a))
        cyl("Face", (dx * 0.58, dy * 0.58, 2.25), 0.4, 0.04, axis='Y', segs=20, rot=(0, 0, a))
        bar("Hands", (dx * 0.61, dy * 0.61, 2.25), (dx * 0.61 + dy * 0.2, dy * 0.61 - dx * 0.2, 2.35), 0.05, 0.04)
        bar("Hands", (dx * 0.61, dy * 0.61, 2.25), (dx * 0.61, dy * 0.61, 2.55), 0.05, 0.04)
        box("Trim", (dx * 0.56, dy * 0.56, 1.0), (0.3 if dx == 0 else 0.04, 0.3 if dy == 0 else 0.04, 0.5), bev=0)
    for sx in (1, -1):
        for sy in (1, -1):
            box("Stone", (sx * 0.5, sy * 0.5, 3.2), (0.12, 0.12, 0.55), bev=0)
    sph("Bell", (0, 0, 3.15), 0.22)
    cyl("Roof", (0, 0, 3.85), 0.85, 0.85, segs=4, r2=0.02, rot=(0, 0, 45))
    rod("Gold", (0, 0, 4.25), (0, 0, 4.6), 0.03)
    sph("Gold", (0, 0, 4.6), 0.07, subdiv=1)


@toy("RobotButler", "Robot Butler", R_, {"Body": (220, 225, 235), "Dark": (40, 45, 55), "Eyes": (90, 220, 255),
     "Bow": (225, 40, 45), "Tray": (255, 200, 50), "Cup": (250, 250, 250), "Tea": (150, 90, 50), "Wheels": (60, 60, 70)},
     neon=("Eyes",), smooth=("Body",))
def b_robotbutler():
    cyl("Wheels", (0, 0, 0.2), 0.7, 0.3, segs=16)
    for k in range(3):
        a = math.radians(k * 120)
        cyl("Dark", (0.6 * math.cos(a), 0.6 * math.sin(a), 0.15), 0.15, 0.12, axis='X', segs=10, rot=(0, 0, k * 120))
    lathe("Body", [(0.55, 0.35), (0.65, 0.8), (0.6, 1.6), (0.5, 1.85), (0.2, 1.95)], segs=16)
    for z in (0.9, 1.15, 1.4):
        sph("Dark", (0, -0.62, z), 0.06, subdiv=1)
    prism("Bow", [(-0.22, 0.12), (0, 0), (-0.22, -0.12)], -0.05, 0.05, c=(0, -0.52, 1.8), rot=(0, 0, 90))
    prism("Bow", [(0.22, 0.12), (0, 0), (0.22, -0.12)], -0.05, 0.05, c=(0, -0.52, 1.8), rot=(0, 0, 90))
    cyl("Dark", (0, 0, 2.05), 0.15, 0.2, segs=10)
    box("Body", (0, 0, 2.45), (0.85, 0.7, 0.6), bev=0.18)
    box("Dark", (0, -0.36, 2.48), (0.65, 0.04, 0.32), bev=0.05)
    for s in (1, -1):
        cyl("Eyes", (s * 0.17, -0.39, 2.5), 0.08, 0.03, axis='Y', segs=10)
        rod("Dark", (s * 0.45, 0, 2.5), (s * 0.55, 0, 2.95), 0.03, segs=4)
        sph("Eyes", (s * 0.55, 0, 2.97), 0.06, subdiv=1)
    rod("Body", (0.6, 0, 1.6), (0.9, -0.35, 1.45), 0.08)
    rod("Body", (0.9, -0.35, 1.45), (0.9, -0.75, 1.5), 0.07)
    cyl("Tray", (0.9, -0.85, 1.58), 0.42, 0.05, segs=18)
    lathe("Cup", [(0.08, 1.6), (0.13, 1.68), (0.14, 1.85)], (0.95, -0.9, 0))
    cyl("Tea", (0.95, -0.9, 1.83), 0.12, 0.02, segs=10)
    rod("Body", (-0.6, 0, 1.6), (-0.8, 0.1, 1.0), 0.08)
    sph("Dark", (-0.8, 0.1, 0.95), 0.1, subdiv=1)


@toy("IcePalace", "Ice Palace", R_, {"Ice": (190, 230, 255), "IceDeep": (120, 190, 245), "Snow": (250, 252, 255),
     "Gold": (255, 210, 80), "Door": (80, 140, 220), "Flake": (220, 245, 255)}, neon=("Flake",), smooth=("Snow",))
def b_icepalace():
    blob("Snow", (0, 0, 0.12), (1.75, 1.6, 0.18), subdiv=2)
    box("Ice", (0, 0.1, 0.8), (2.2, 1.6, 1.3), bev=0.06)
    for x, h, r in ((-1.15, 2.3, 0.4), (1.15, 2.3, 0.4), (-0.55, 2.9, 0.35), (0.55, 2.9, 0.35), (0, 3.3, 0.45)):
        cyl("IceDeep" if x == 0 else "Ice", (x, 0.1 if x else 0.3, h / 2), r, h, segs=6)
        cyl("IceDeep", (x, 0.1 if x else 0.3, h + 0.45), r + 0.08, 0.9, segs=6, r2=0.02)
        sph("Gold", (x, 0.1 if x else 0.3, h + 0.95), 0.07, subdiv=1)
    cyl("Door", (0, -0.71, 0.75), 0.35, 0.04, axis='Y', segs=14)
    box("Door", (0, -0.71, 0.48), (0.7, 0.04, 0.55), bev=0)
    for k in range(7):
        box("Snow", (-0.9 + k * 0.3, -0.25, 1.5), (0.2, 0.2, 0.18), bev=0.05)
    c = (0, -0.72, 1.85)
    for k in range(3):
        a = k * 60
        box("Flake", (c[0], c[1] - 0.08, c[2]), (0.7, 0.04, 0.07), (0, a, 0), bev=0)
    for k in range(6):
        a = math.radians(k * 60)
        cyl("Ice", (1.4 * math.cos(a) * 0.95, 1.2 * math.sin(a) - 0.1, 0.35), 0.12, 0.6, segs=5, r2=0.0)


@toy("DragonEggIncubator", "Dragon Egg Incubator", R_, {"Base": (60, 65, 80), "Metal": (170, 175, 190), "Glass": (200, 235, 255),
     "Egg": (110, 60, 170), "Spots": (255, 140, 40), "Coils": (255, 120, 40), "Pipes": (190, 140, 60), "Gauge": (250, 250, 250),
     "Needle": (225, 40, 45)}, neon=("Coils", "Spots"), glass=("Glass",), smooth=("Egg",))
def b_dragoneggincubator():
    cyl("Base", (0, 0, 0.3), 1.3, 0.6, segs=16)
    cyl("Metal", (0, 0, 0.65), 1.1, 0.1, segs=16)
    blob("Egg", (0, 0, 1.4), (0.5, 0.5, 0.7), subdiv=3)
    for k in range(9):
        a = math.radians(k * 80)
        z = 1.05 + (k % 3) * 0.3
        rr = 0.5 * math.sqrt(max(0.05, 1 - ((z - 1.4) / 0.7) ** 2))
        blob("Spots", (rr * math.cos(a), rr * math.sin(a), z), (0.11, 0.11, 0.11), subdiv=1)
    lathe("Glass", [(1.0, 0.7)] + [(1.0 * math.cos(math.radians(a)), 1.1 + 1.25 * math.sin(math.radians(a))) for a in range(0, 91, 15)], segs=18)
    torus("Metal", (0, 0, 0.75), 1.02, 0.07, seg=20, ring=4)
    for z in (0.2, 0.35, 0.5):
        torus("Coils", (0, 0, z), 1.31, 0.04, seg=20, ring=3)
    for s in (1, -1):
        path("Pipes", [(s * 1.3, 0.3, 0.4), (s * 1.6, 0.3, 0.6), (s * 1.6, 0.3, 1.6), (s * 0.95, 0.3, 1.9)], 0.07)
    cyl("Gauge", (0.55, -1.2, 0.35), 0.2, 0.06, axis='Y', segs=14)
    bar("Needle", (0.55, -1.24, 0.35), (0.65, -1.24, 0.48), 0.03)


@toy("FighterJet", "Toy Fighter Jet", R_, {"Body": (130, 140, 155), "Dark": (60, 65, 75), "Glass": (60, 160, 230),
     "Red": (225, 40, 45), "Flame": (255, 140, 30), "Missiles": (250, 250, 250), "Stand": (60, 60, 70)},
     neon=("Flame",), glass=("Glass",))
def b_fighterjet():
    box("Stand", (0, 0.3, 0.08), (1.6, 1.6, 0.16), bev=0.05)
    rod("Stand", (0, 0.3, 0.16), (0, 0.2, 1.2), 0.08)
    rod("Body", (0, 1.4, 1.4), (0, -1.2, 1.4), 0.26, segs=12)
    rod("Body", (0, -1.2, 1.4), (0, -1.85, 1.4), 0.26, segs=12, r2=0.02)
    blob("Glass", (0, -0.85, 1.65), (0.17, 0.5, 0.17), subdiv=2)
    for s in (1, -1):
        # wing as a flat prism in the XY plane
        prism("Body", [(-0.6, 0.0), (0.6, 1.4), (0.95, 1.4), (0.95, 0.0)], -0.04, 0.04, c=(0, 0, 1.38), rot=(0, 90 * s, 0) if s > 0 else (0, -90, 0))
        prism("Body", [(0.9, 0), (1.35, 0.55), (1.45, 0.55), (1.4, 0)], -0.03, 0.03, c=(s * 0.18, 0, 1.55), rot=(0, s * -20, 0))
        rod("Missiles", (s * 0.9, -0.05, 1.28), (s * 0.9, 0.7, 1.28), 0.06, segs=8)
        cyl("Red", (s * 0.9, -0.12, 1.28), 0.06, 0.15, axis='Y', segs=8, r2=0.01)
    cyl("Flame", (0, 1.55, 1.4), 0.2, 0.35, axis='Y', segs=10, r2=0.04)
    cyl("Dark", (0, 1.42, 1.4), 0.24, 0.1, axis='Y', segs=12)
    torus("Red", (0, -1.25, 1.4), 0.26, 0.04, rot=(90, 0, 0), seg=12, ring=4)


@toy("CarnivalBooth", "Carnival Game Booth", R_, {"Booth": (250, 250, 250), "Red": (225, 40, 45), "Counter": (255, 205, 40),
     "Bottles": (90, 200, 120), "Plush1": (250, 140, 190), "Plush2": (120, 180, 255), "Sign": (255, 240, 140), "Wood": (190, 140, 90),
     "Balls": (255, 140, 30)}, neon=("Sign",), smooth=("Plush1", "Plush2"))
def b_carnivalbooth():
    box("Wood", (0, 0.2, 0.08), (2.8, 2.0, 0.16), bev=0.04)
    box("Booth", (0, 0.95, 1.6), (2.6, 0.12, 2.9), bev=0.03)
    for s in (1, -1):
        box("Red", (s * 1.25, 0.2, 1.6), (0.12, 1.6, 2.9), bev=0.03)
        for k in range(3):
            box("Booth", (s * 1.25, -0.3 + k * 0.5, 1.6), (0.13, 0.25, 2.9), bev=0)
    box("Counter", (0, -0.55, 0.65), (2.6, 0.45, 0.12), bev=0.03)
    box("Red", (0, -0.55, 0.35), (2.5, 0.35, 0.5), bev=0.03)
    for k in range(10):
        prism("Red" if k % 2 == 0 else "Booth", [(0, 0), (1.0, 0), (1.1, -0.4), (0, -0.4)], -0.13, 0.13,
              c=(-1.17 + k * 0.26, -0.55, 3.15), rot=(0, 0, 90))
    box("Red", (0, 0.2, 3.15), (2.7, 1.6, 0.1), bev=0.02)
    box("Sign", (0, -0.6, 3.4), (1.6, 0.06, 0.4), bev=0.04)
    rows = [(-0.3, 0), (0.0, 0), (0.3, 0), (-0.15, 1), (0.15, 1), (0, 2)]
    for x, r in rows:
        lathe("Bottles", [(0.1, 0.71 + r * 0.42), (0.12, 0.9 + r * 0.42), (0.05, 1.05 + r * 0.42), (0.05, 1.12 + r * 0.42)], (x, 0.0, 0))
    for p, part in (((-0.85, 0.75, 2.2), "Plush1"), ((0.85, 0.75, 2.2), "Plush2"), ((0.85, 0.75, 1.45), "Plush1"), ((-0.85, 0.75, 1.45), "Plush2")):
        sph(part, p, 0.3)
        sph(part, (p[0], p[1] - 0.05, p[2] + 0.38), 0.2)
        for s in (1, -1):
            sph(part, (p[0] + s * 0.14, p[1] - 0.05, p[2] + 0.56), 0.07, subdiv=1)
    for x in (0.7, 0.9, 1.05):
        sph("Balls", (x, -0.6, 0.79), 0.08, subdiv=1)


@toy("PirateCannon", "Pirate Cannon", R_, {"Carriage": (140, 90, 50), "Barrel": (55, 55, 65), "Gold": (255, 200, 50),
     "Wheels": (110, 70, 40), "Balls": (35, 35, 40), "Flag": (30, 30, 35), "Skull": (250, 250, 250), "Pole": (140, 90, 50),
     "Deck": (180, 130, 80)})
def b_piratecannon():
    box("Deck", (0, 0.1, 0.06), (2.8, 3.0, 0.12), bev=0.03)
    for i in range(6):
        box("Carriage", (-1.15 + i * 0.46, 0.1, 0.125), (0.02, 3.0, 0.01), bev=0)
    box("Carriage", (0, 0.2, 0.6), (1.0, 1.6, 0.35), bev=0.04)
    box("Carriage", (0, 0.6, 0.9), (1.0, 0.7, 0.35), bev=0.04)
    for s in (1, -1):
        for y in (-0.35, 0.7):
            cyl("Wheels", (s * 0.6, y, 0.38), 0.33, 0.14, axis='X', segs=12)
            cyl("Gold", (s * 0.68, y, 0.38), 0.08, 0.04, axis='X', segs=8)
    rod("Barrel", (0, 0.75, 1.05), (0, -1.05, 1.4), 0.36, segs=14, r2=0.26)
    for t in (0.0, 0.45, 1.0):
        p = (0, 0.75 - 1.8 * t, 1.05 + 0.35 * t)
        q = (0, 0.75 - 1.8 * (t + 0.04), 1.05 + 0.35 * (t + 0.04))
        rod("Gold", p, q, 0.39 - 0.1 * t, segs=14)
    sph("Barrel", (0, 0.85, 1.03), 0.22)
    sph("Gold", (0, 1.05, 1.0), 0.1, subdiv=1)
    for k in range(3):
        sph("Balls", (-0.9 + k * 0.25, -0.9, 0.24), 0.12)
    sph("Balls", (-0.78, -0.9, 0.42), 0.12)
    rod("Pole", (1.1, 1.2, 0.12), (1.1, 1.2, 3.0), 0.04)
    box("Flag", (1.1, 0.75, 2.6), (0.03, 0.9, 0.6), bev=0)
    sph("Skull", (1.08, 0.75, 2.65), 0.14, subdiv=1)
    for s in (1, -1):
        bar("Skull", (1.07, 0.75 - 0.25, 2.65 + s * 0.2), (1.07, 0.75 + 0.25, 2.65 - s * 0.2), 0.04)


@toy("GoldMineCart", "Gold Mine Cart", R_, {"Rails": (120, 120, 130), "Sleepers": (120, 80, 45), "Cart": (150, 100, 60),
     "Metal": (80, 80, 90), "Gold": (255, 200, 40), "Gems": (80, 220, 255), "Gems2": (255, 70, 150), "Lantern": (255, 220, 120),
     "Wheels": (50, 50, 55)}, neon=("Lantern",))
def b_goldminecart():
    for i in range(6):
        box("Sleepers", (0, -1.3 + i * 0.52, 0.06), (1.6, 0.25, 0.12), bev=0.02)
    for s in (1, -1):
        box("Rails", (s * 0.55, 0, 0.17), (0.08, 3.0, 0.1), bev=0)
    box("Cart", (0, 0, 0.95), (1.4, 1.9, 0.95), bev=0.06)
    for z in (0.6, 1.35):
        box("Metal", (0, 0, z), (1.45, 1.95, 0.1), bev=0.02)
    for s in (1, -1):
        for y in (-0.6, 0.6):
            cyl("Wheels", (s * 0.55, y, 0.38), 0.24, 0.12, axis='X', segs=12)
    import random as _r
    _r.seed(7)
    for i in range(16):
        p = (_r.uniform(-0.5, 0.5), _r.uniform(-0.7, 0.7), 1.45 + _r.uniform(0, 0.35) * (1 - abs(i - 8) / 10))
        blob("Gold", p, (0.2, 0.18, 0.16), rot=(0, 0, _r.uniform(0, 90)), subdiv=1)
    for p, c in (((0.2, -0.3, 1.85), "Gems"), ((-0.25, 0.35, 1.8), "Gems2"), ((0.1, 0.5, 1.75), "Gems")):
        cyl(c, p, 0.13, 0.25, segs=6, r2=0.0)
    rod("Metal", (0.65, -0.95, 1.4), (0.65, -0.95, 2.1), 0.03)
    box("Metal", (0.65, -0.95, 2.15), (0.25, 0.25, 0.06), bev=0)
    box("Lantern", (0.65, -0.95, 2.35), (0.2, 0.2, 0.3), bev=0.03)
    box("Metal", (0.65, -0.95, 2.53), (0.25, 0.25, 0.06), bev=0)
