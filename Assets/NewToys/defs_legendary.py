# New Legendary toys (roster 135-145). Front = Blender -Y. Sizes are auto-scaled by build_new_toys.py.
R_ = "Legendary"


@toy("DragonPlush", "Dragon Plush", R_, {"Body": (70, 180, 90), "Belly": (255, 225, 120), "Wings": (40, 130, 200),
     "Horns": (250, 245, 225), "Spikes": (255, 140, 30), "Eyes": (30, 30, 35), "White": (250, 250, 250)},
     smooth=("Body", "Belly"))
def b_dragonplush():
    blob("Body", (0, 0.1, 0.8), (0.8, 0.75, 0.8), subdiv=3)
    blob("Belly", (0, -0.4, 0.75), (0.55, 0.35, 0.6), subdiv=2)
    blob("Body", (0, -0.15, 1.9), (0.62, 0.58, 0.5), subdiv=3)
    blob("Body", (0, -0.65, 1.8), (0.38, 0.35, 0.25), subdiv=2)
    for s in (1, -1):
        sph("Eyes", (s * 0.12, -0.95, 1.9), 0.04, subdiv=1)
        sph("White", (s * 0.27, -0.6, 2.05), 0.13)
        sph("Eyes", (s * 0.27, -0.71, 2.05), 0.07, subdiv=1)
        rod("Horns", (s * 0.3, 0.05, 2.25), (s * 0.45, 0.25, 2.75), 0.1, segs=8, r2=0.02)
        prism("Wings", [(0, 0), (0.4, 0.9), (0.7, 0.55), (1.0, 1.0), (1.1, 0.15)], -0.03, 0.03,
              c=(s * 0.35, 0.55, 1.05), rot=(0, 0, -s * 45))
        blob("Body", (s * 0.4, -0.5, 0.18), (0.25, 0.32, 0.18), subdiv=2)
        blob("Body", (s * 0.7, -0.3, 1.0), (0.2, 0.35, 0.2), rot=(-30, 0, 0), subdiv=2)
    path("Body", [(0, 0.7, 0.4), (0.4, 1.2, 0.3), (0.9, 1.4, 0.4), (1.2, 1.3, 0.7)], 0.17)
    prism("Spikes", [(0, 0), (0.25, 0.3), (0.4, 0)], -0.02, 0.02, c=(1.2, 1.3, 0.7), rot=(0, -30, 0))
    for z, y in ((2.35, 0.0), (2.0, 0.45), (1.45, 0.75), (0.95, 0.85)):
        prism("Spikes", [(-0.15, 0), (0, 0.25), (0.15, 0)], -0.04, 0.04, c=(0, y, z), rot=(-30, 0, 0))


@toy("ToyCarousel", "Toy Carousel", R_, {"Base": (250, 250, 250), "Trim": (255, 200, 50), "Canopy": (225, 40, 45),
     "CStripe": (250, 250, 250), "Pole": (255, 200, 50), "Horse1": (250, 250, 250), "Horse2": (250, 160, 200),
     "Saddle": (60, 120, 230), "Lights": (255, 240, 150)}, neon=("Lights",))
def b_toycarousel():
    cyl("Base", (0, 0, 0.15), 1.6, 0.3, segs=24)
    torus("Trim", (0, 0, 0.3), 1.6, 0.06, seg=24, ring=4)
    cyl("Pole", (0, 0, 1.6), 0.15, 2.6, segs=12)
    cyl("Trim", (0, 0, 2.85), 1.65, 0.2, segs=24)
    for k in range(12):
        cyl("Canopy" if k % 2 == 0 else "CStripe", (0, 0, 3.3), 1.7, 0.7, segs=3, r2=0.02, rot=(0, 0, k * 30))
        a = math.radians(k * 30 + 15)
        sph("Lights", (1.66 * math.cos(a), 1.66 * math.sin(a), 2.85), 0.07, subdiv=1)
    sph("Trim", (0, 0, 3.75), 0.15)
    for k in range(4):
        a = math.radians(45 + k * 90)
        x, y = 1.1 * math.cos(a), 1.1 * math.sin(a)
        h = "Horse1" if k % 2 == 0 else "Horse2"
        z = 1.25 + (0.2 if k % 2 else 0)
        rod("Pole", (x, y, 0.3), (x, y, 2.75), 0.035, segs=6)
        yaw = math.degrees(a) + 90
        box(h, (x, y, z), (0.7, 0.25, 0.3), (0, 0, yaw), bev=0.08)
        hx, hy = x + 0.38 * math.cos(math.radians(yaw)), y + 0.38 * math.sin(math.radians(yaw))
        box(h, (hx, hy, z + 0.3), (0.25, 0.18, 0.4), (0, -20, yaw), bev=0.05)
        box("Saddle", (x, y, z + 0.17), (0.3, 0.28, 0.06), (0, 0, yaw), bev=0.02)
        for d in (-0.25, 0.25):
            lx, ly = x + d * math.cos(math.radians(yaw)), y + d * math.sin(math.radians(yaw))
            box(h, (lx, ly, z - 0.3), (0.08, 0.08, 0.35), (0, 0, yaw), bev=0)


@toy("LoopRaceTrack", "Loop Race Track", R_, {"Track": (255, 120, 30), "Base": (60, 60, 70), "Tower": (40, 110, 220),
     "Car": (225, 40, 45), "Wheels": (35, 35, 40), "Flag": (250, 250, 250), "Check": (30, 30, 35)})
def b_loopracetrack():
    box("Base", (0, 0, 0.06), (3.2, 2.2, 0.12), bev=0.04)
    # loop in the YZ plane at x = 0.4
    n = 22
    R = 0.95
    cz = 0.15 + R
    for i in range(n):
        a0 = math.radians(-90 + i * 360 / n)
        a1 = math.radians(-90 + (i + 1) * 360 / n)
        xo = 0.35 * (i / n) - 0.17
        p0 = (0.4 + xo, R * math.cos(a0), cz + R * math.sin(a0))
        p1 = (0.4 + xo + 0.35 / n, R * math.cos(a1), cz + R * math.sin(a1))
        bar("Track", p0, p1, 0.45, 0.05)
    # ramp from the tower into the loop
    box("Tower", (-1.2, 0.6, 1.0), (0.5, 0.5, 2.0), bev=0.05)
    bar("Track", (-1.2, 0.6, 2.0), (-0.1, -0.1, 0.18), 0.45, 0.05)
    bar("Track", (0.6, -0.1, 0.18), (1.5, -0.6, 0.15), 0.45, 0.05)
    rod("Flag", (-1.2, 0.6, 2.0), (-1.2, 0.6, 2.6), 0.03)
    for i in range(2):
        for j in range(2):
            box("Check" if (i + j) % 2 else "Flag", (-1.05 + i * 0.15, 0.6, 2.45 - j * 0.15), (0.15, 0.02, 0.15), bev=0)
    box("Car", (1.2, -0.45, 0.32), (0.4, 0.7, 0.18), (0, 0, 30), bev=0.06)
    box("Car", (1.22, -0.4, 0.45), (0.3, 0.35, 0.12), (0, 0, 30), bev=0.04)
    for dx, dy in ((0.25, 0.2), (-0.15, 0.37), (0.4, -0.15), (-0.0, 0.0)):
        cyl("Wheels", (1.0 + dx, -0.6 + dy, 0.27), 0.09, 0.07, axis='X', segs=8, rot=(0, 0, 30))


@toy("VendingMachine", "Toy Vending Machine", R_, {"Body": (225, 40, 45), "Glass": (190, 225, 245), "Shelves": (190, 195, 205),
     "Snack1": (255, 205, 40), "Snack2": (60, 180, 240), "Snack3": (120, 210, 80), "Snack4": (250, 120, 190),
     "Panel": (40, 40, 45), "Buttons": (90, 255, 120), "Sign": (255, 240, 160), "Slot": (30, 30, 35)},
     neon=("Buttons", "Sign"), glass=("Glass",))
def b_vendingmachine():
    box("Body", (0, 0, 1.6), (2.0, 1.4, 3.2), bev=0.1)
    box("Glass", (-0.25, -0.71, 1.75), (1.35, 0.04, 2.1), bev=0)
    cols = ["Snack1", "Snack2", "Snack3", "Snack4"]
    for r in range(4):
        z = 0.95 + r * 0.5
        box("Shelves", (-0.25, -0.45, z - 0.15), (1.3, 0.5, 0.04), bev=0)
        for c in range(4):
            box(cols[(r + c) % 4], (-0.75 + c * 0.33, -0.5, z + 0.03), (0.24, 0.12, 0.32), bev=0.03)
    box("Panel", (0.72, -0.71, 1.9), (0.42, 0.04, 1.2), bev=0)
    for i in range(6):
        sph("Buttons", (0.62 + (i % 2) * 0.2, -0.74, 2.3 - (i // 2) * 0.22), 0.06, subdiv=1)
    box("Slot", (0.72, -0.74, 1.45), (0.2, 0.03, 0.06), bev=0)
    box("Slot", (-0.25, -0.71, 0.4), (1.2, 0.04, 0.35), bev=0)
    box("Sign", (0, -0.71, 3.0), (1.7, 0.04, 0.3), bev=0)


@toy("TalkingOwl", "Talking Owl", R_, {"Fur": (120, 80, 200), "Belly": (250, 210, 230), "Eyes": (250, 250, 250),
     "Pupils": (30, 30, 35), "Iris": (60, 200, 230), "Beak": (255, 175, 40), "Feet": (255, 175, 40), "Tufts": (250, 120, 190)},
     smooth=("Fur", "Belly"))
def b_talkingowl():
    blob("Fur", (0, 0, 1.1), (1.0, 0.9, 1.1), subdiv=3)
    blob("Belly", (0, -0.55, 0.85), (0.65, 0.4, 0.65), subdiv=2)
    for s in (1, -1):
        sph("Eyes", (s * 0.35, -0.65, 1.55), 0.3)
        sph("Iris", (s * 0.35, -0.88, 1.55), 0.18)
        sph("Pupils", (s * 0.35, -0.98, 1.55), 0.1)
        rod("Tufts", (s * 0.5, -0.1, 1.95), (s * 0.85, -0.1, 2.55), 0.18, segs=8, r2=0.02)
        blob("Fur", (s * 0.95, 0.05, 1.05), (0.2, 0.5, 0.55), rot=(0, s * 15, 0), subdiv=2)
        for k in (-1, 0, 1):
            blob("Feet", (s * 0.35 + k * 0.12, -0.55, 0.08), (0.07, 0.18, 0.07), subdiv=1)
    cyl("Beak", (0, -0.9, 1.22), 0.15, 0.3, axis='Y', segs=8, r2=0.02)
    for k in range(3):
        blob("Fur", (0, -0.85, 0.65 + k * 0.18), (0.35 - k * 0.05, 0.06, 0.05), subdiv=1)


@toy("AirHockeyTable", "Air Hockey Table", R_, {"Table": (40, 110, 220), "Top": (250, 250, 250), "Rail": (225, 40, 45),
     "Lines": (225, 40, 45), "Goal": (40, 40, 45), "Mallet1": (255, 205, 40), "Mallet2": (90, 220, 90), "Puck": (40, 40, 45),
     "Legs": (60, 60, 70)})
def b_airhockeytable():
    box("Table", (0, 0, 1.0), (2.0, 3.4, 0.4), bev=0.08)
    box("Top", (0, 0, 1.22), (1.75, 3.15, 0.04), bev=0)
    for s in (1, -1):
        box("Rail", (s * 0.95, 0, 1.33), (0.12, 3.4, 0.2), bev=0.04)
        box("Rail", (s * 0.6, 1.65, 1.33), (0.7, 0.12, 0.2), bev=0.04)
        box("Rail", (s * 0.6, -1.65, 1.33), (0.7, 0.12, 0.2), bev=0.04)
        box("Goal", (0, s * 1.65, 1.25), (0.5, 0.1, 0.1), bev=0)
        for t in (1, -1):
            box("Legs", (s * 0.8, t * 1.4, 0.4), (0.18, 0.18, 0.8), bev=0.03)
    box("Lines", (0, 0, 1.245), (1.75, 0.05, 0.01), bev=0)
    torus("Lines", (0, 0, 1.245), 0.35, 0.025, seg=20, ring=3)
    cyl("Mallet1", (0.2, -1.1, 1.31), 0.22, 0.12, segs=14)
    cyl("Mallet1", (0.2, -1.1, 1.45), 0.08, 0.2, segs=10)
    sph("Mallet1", (0.2, -1.1, 1.58), 0.1)
    cyl("Mallet2", (-0.3, 1.0, 1.31), 0.22, 0.12, segs=14)
    cyl("Mallet2", (-0.3, 1.0, 1.45), 0.08, 0.2, segs=10)
    sph("Mallet2", (-0.3, 1.0, 1.58), 0.1)
    cyl("Puck", (-0.2, -0.35, 1.27), 0.14, 0.05, segs=14)


@toy("BattleMech", "Battle Mech", R_, {"Armor": (230, 230, 235), "Dark": (60, 65, 80), "Accent": (255, 140, 30),
     "Glass": (90, 200, 255), "Eyes": (255, 60, 60), "Barrels": (40, 40, 45)}, neon=("Eyes",), glass=("Glass",))
def b_battlemech():
    for s in (1, -1):
        box("Dark", (s * 0.45, -0.1, 0.12), (0.5, 0.8, 0.24), bev=0.06)
        box("Armor", (s * 0.45, 0, 0.6), (0.4, 0.45, 0.8), (8, 0, 0), bev=0.08)
        box("Dark", (s * 0.45, 0.05, 1.05), (0.32, 0.32, 0.3), bev=0.05)
        box("Armor", (s * 0.45, 0, 1.45), (0.45, 0.5, 0.6), bev=0.08)
        box("Accent", (s * 0.45, -0.26, 1.45), (0.3, 0.04, 0.3), bev=0)
    box("Dark", (0, 0, 1.85), (1.0, 0.7, 0.4), bev=0.08)
    box("Armor", (0, 0, 2.35), (1.4, 1.0, 0.75), bev=0.15)
    box("Glass", (0, -0.51, 2.45), (0.6, 0.04, 0.35), bev=0)
    for s in (1, -1):
        sph("Eyes", (s * 0.2, -0.53, 2.45), 0.07, subdiv=1)
        box("Accent", (s * 0.95, 0, 2.55), (0.5, 0.7, 0.5), bev=0.1)
        box("Dark", (s * 0.95, -0.1, 2.0), (0.3, 0.3, 0.6), bev=0.05)
        box("Armor", (s * 0.95, -0.25, 1.55), (0.38, 0.6, 0.38), bev=0.08)
        for k in (-1, 1):
            rod("Barrels", (s * 0.95 + k * 0.08, -0.5, 1.55), (s * 0.95 + k * 0.08, -1.1, 1.55), 0.06, segs=8)
    box("Dark", (0.95, 0.1, 3.05), (0.45, 0.6, 0.35), bev=0.06)
    for i in range(2):
        for j in range(2):
            cyl("Accent", (0.85 + i * 0.2, -0.21, 2.97 + j * 0.16), 0.06, 0.05, axis='Y', segs=8)


@toy("WizardWand", "Wizard Wand", R_, {"Cushion": (140, 50, 180), "Tassels": (255, 205, 40), "Pedestal": (60, 60, 80),
     "Wand": (110, 70, 40), "Gold": (255, 205, 40), "Star": (255, 240, 120), "Orbs": (150, 220, 255)},
     neon=("Star", "Orbs"), smooth=("Cushion",))
def b_wizardwand():
    cyl("Pedestal", (0, 0, 0.4), 0.7, 0.8, segs=8, r2=0.5)
    cyl("Pedestal", (0, 0, 0.85), 0.75, 0.12, segs=8)
    blob("Cushion", (0, 0, 1.05), (0.8, 0.8, 0.22), subdiv=2)
    for sx in (1, -1):
        for sy in (1, -1):
            sph("Tassels", (sx * 0.65, sy * 0.65, 0.95), 0.08, subdiv=1)
    rod("Wand", (-0.5, 0.3, 1.25), (0.35, -0.2, 2.9), 0.07, segs=8, r2=0.05)
    rod("Gold", (-0.5, 0.3, 1.25), (-0.3, 0.18, 1.65), 0.09, segs=8)
    star("Star", (0.4, -0.23, 3.1), 0.42, 0.18, 0.12)
    pts = [(0.4 + 0.6 * math.cos(t), -0.23 + 0.3 * math.sin(t), 1.5 + t * 0.25) for t in [i * 0.5 for i in range(12)]]
    for i, p in enumerate(pts):
        sph("Orbs", p, 0.06 + 0.02 * (i % 2), subdiv=1)


@toy("ToyJetSki", "Toy Jet Ski", R_, {"Hull": (250, 250, 250), "Accent": (255, 60, 120), "Seat": (40, 40, 45),
     "Handle": (60, 60, 70), "Water": (60, 170, 245), "Foam": (240, 250, 255), "Stand": (190, 195, 205)}, smooth=("Foam",))
def b_toyjetski():
    cyl("Water", (0, 0, 0.1), 1.6, 0.2, segs=20)
    for p in ((-0.8, 1.0, 0.25), (0.7, 1.1, 0.3), (0.9, -1.0, 0.2), (-0.6, -1.2, 0.25), (0, 1.45, 0.35)):
        sph("Foam", p, 0.25)
    rod("Stand", (0, 0, 0.2), (0, 0, 0.55), 0.1)
    prism("Hull", [(-1.6, 0.95), (-1.0, 0.6), (1.2, 0.6), (1.3, 1.1), (-1.2, 1.15)], -0.5, 0.5)
    prism("Accent", [(-1.62, 0.95), (-1.0, 0.62), (1.2, 0.62), (1.21, 0.78), (-1.1, 0.78)], -0.52, 0.52)
    blob("Hull", (0, -0.6, 1.25), (0.35, 0.6, 0.2), subdiv=2)
    blob("Seat", (0, 0.5, 1.3), (0.28, 0.65, 0.16), subdiv=2)
    rod("Handle", (0, -0.45, 1.3), (0, -0.25, 1.65), 0.05)
    rod("Handle", (-0.45, -0.25, 1.65), (0.45, -0.25, 1.65), 0.05)
    for s in (1, -1):
        cyl("Accent", (s * 0.45, -0.25, 1.65), 0.07, 0.2, axis='X', segs=8)


@toy("IglooPlayhouse", "Igloo Playhouse", R_, {"Ice": (225, 240, 255), "Lines": (170, 205, 235), "Snow": (250, 252, 255),
     "Door": (40, 60, 100), "Flag": (225, 40, 45), "Pole": (190, 195, 205), "Window": (120, 200, 250)},
     smooth=("Snow",), glass=("Window",))
def b_iglooplayhouse():
    blob("Snow", (0, 0, 0.1), (1.7, 1.7, 0.15), subdiv=2)
    lathe("Ice", [(1.4, 0.1)] + [(1.4 * math.cos(math.radians(a)), 0.1 + 1.4 * math.sin(math.radians(a))) for a in range(15, 91, 15)], segs=20)
    for a in (20, 42, 64):
        r = 1.42 * math.cos(math.radians(a))
        torus("Lines", (0, 0, 0.1 + 1.42 * math.sin(math.radians(a))), r, 0.035, seg=24, ring=3)
    for k in range(8):
        ang = k * 45
        rod("Lines", (1.42 * math.cos(math.radians(ang)), 1.42 * math.sin(math.radians(ang)), 0.12),
            (1.33 * math.cos(math.radians(ang)), 1.33 * math.sin(math.radians(ang)), 0.55), 0.03, segs=4)
    cyl("Ice", (0, -1.35, 0.55), 0.6, 0.8, axis='Y', segs=14)
    box("Ice", (0, -1.35, 0.3), (1.2, 0.8, 0.5), bev=0.05)
    cyl("Door", (0, -1.76, 0.55), 0.42, 0.04, axis='Y', segs=14)
    box("Door", (0, -1.76, 0.33), (0.84, 0.04, 0.45), bev=0)
    cyl("Window", (0.85, -0.85, 1.05), 0.2, 0.05, axis='Y', segs=12, rot=(0, 0, -45))
    rod("Pole", (0, 0, 1.45), (0, 0, 2.35), 0.03)
    prism("Flag", [(0, 2.05), (0, 2.35), (0.5, 2.2)], -0.015, 0.015, rot=(0, 0, 90))


@toy("SharkPlush", "Shark Plush", R_, {"Body": (90, 140, 200), "Belly": (250, 250, 250), "Teeth": (250, 250, 250),
     "Mouth": (200, 60, 80), "Eyes": (30, 30, 35)}, smooth=("Body", "Belly"))
def b_sharkplush():
    blob("Body", (0, 0, 0.75), (0.75, 1.6, 0.7), subdiv=3)
    blob("Belly", (0, -0.2, 0.45), (0.6, 1.3, 0.4), subdiv=2)
    prism("Body", [(0, 0), (0.55, 1.0), (0.7, 0)], -0.07, 0.07, c=(0, -0.2, 1.3), rot=(0, 0, 0))
    prism("Body", [(0, 0), (0.6, 0.8), (0.9, 0.85), (0.6, 0), (0.9, -0.7), (0.6, -0.6)], -0.07, 0.07, c=(0, 1.4, 0.8))
    for s in (1, -1):
        prism("Body", [(0, 0), (0.5, -0.5), (0.7, -0.4), (0.4, 0)], -0.05, 0.05, c=(s * 0.6, -0.4, 0.5), rot=(0, s * 60, 0))
        sph("Eyes", (s * 0.45, -1.15, 0.95), 0.08)
    blob("Mouth", (0, -1.35, 0.6), (0.35, 0.1, 0.14), subdiv=2)
    for k in range(5):
        x = -0.24 + k * 0.12
        cyl("Teeth", (x, -1.43, 0.69), 0.04, 0.09, segs=4, r2=0.0, rot=(180, 0, 0))
