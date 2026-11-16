# New Divine toys (roster 176-183). Front = Blender -Y. Sizes are auto-scaled by build_new_toys.py.
R_ = "Divine"


@toy("PlanetariumGlobe", "Planetarium Globe", R_, {"Globe": (30, 40, 90), "Stars": (255, 245, 180), "Ring": (255, 200, 50),
     "Stand": (60, 50, 90), "Base": (40, 35, 60), "Planet": (255, 130, 60), "Moon": (220, 220, 235)},
     neon=("Stars",), smooth=("Globe",))
def b_planetariumglobe():
    cyl("Base", (0, 0, 0.12), 1.0, 0.24, segs=8)
    cyl("Stand", (0, 0, 0.6), 0.18, 0.8, segs=10, r2=0.1)
    sph("Globe", (0, 0, 2.0), 0.95, subdiv=3)
    pts = arc((0, 0, 2.0), 1.12, -70, 250, 24, plane='XZ')
    path("Ring", pts, 0.05)
    rod("Ring", pts[0], (0, 0, 1.0), 0.05)
    import random as _r
    _r.seed(3)
    for i in range(26):
        u, v = _r.uniform(0, 2 * math.pi), _r.uniform(-1, 1)
        r = math.sqrt(1 - v * v)
        p = (0.97 * r * math.cos(u), 0.97 * r * math.sin(u), 2.0 + 0.97 * v)
        sph("Stars", p, 0.05 + 0.03 * (i % 3 == 0), subdiv=1)
    torus("Ring", (0, 0, 2.0), 1.3, 0.035, rot=(70, 0, 20), seg=28, ring=3)
    sph("Planet", (1.25, -0.4, 2.4), 0.16)
    sph("Moon", (-1.15, 0.3, 1.6), 0.11, subdiv=1)


@toy("PhoenixPlush", "Phoenix Plush", R_, {"Body": (255, 110, 30), "Belly": (255, 210, 60), "Wings": (240, 50, 40),
     "Tips": (255, 230, 80), "Beak": (255, 200, 40), "Eyes": (30, 30, 35), "Flame": (255, 170, 40), "Perch": (120, 80, 45)},
     neon=("Flame",), smooth=("Body", "Belly"))
def b_phoenixplush():
    rod("Perch", (-1.0, 0.2, 0.25), (1.0, 0.2, 0.25), 0.12)
    for s in (1, -1):
        bar("Perch", (s * 0.8, 0.2, 0.25), (s * 0.9, 0.2, 0.0), 0.1)
    blob("Body", (0, 0.1, 1.15), (0.6, 0.55, 0.75), subdiv=3)
    blob("Belly", (0, -0.25, 1.05), (0.42, 0.3, 0.5), subdiv=2)
    sph("Body", (0, -0.05, 2.05), 0.45, subdiv=3)
    cyl("Beak", (0, -0.5, 2.0), 0.1, 0.25, axis='Y', segs=6, r2=0.0)
    for s in (1, -1):
        sph("Eyes", (s * 0.18, -0.38, 2.15), 0.06, subdiv=1)
        for k, (l, z) in enumerate(((1.4, 1.7), (1.25, 1.45), (1.05, 1.2))):
            pts = [(s * 0.4, 0.2, z), (s * (0.4 + l * 0.6), 0.25, z + 0.55 - k * 0.1), (s * (0.4 + l), 0.3, z + 0.9 - k * 0.25)]
            path("Wings", pts, 0.13 - k * 0.02, segs=6)
            sph("Tips", pts[-1], 0.13 - k * 0.02, subdiv=1)
        for k in range(3):
            rod("Beak", (s * (0.15 + k * 0.1), -0.3, 0.45), (s * (0.15 + k * 0.1), -0.45, 0.3), 0.04, segs=4)
    for k in range(5):
        a = math.radians(-40 + k * 20)
        rod("Flame", (0, -0.05, 2.4), (math.sin(a) * 0.4, 0.1, 2.85 + 0.15 * (k % 2)), 0.06, segs=6, r2=0.02)
    for k in range(5):
        a = math.radians(-30 + k * 15)
        p = (math.sin(a) * 0.9, 1.3, 0.4 - abs(k - 2) * 0.1)
        rod("Flame", (0, 0.55, 0.85), p, 0.08, segs=6, r2=0.03)
        sph("Tips", p, 0.08, subdiv=1)


@toy("SpaceStation", "Toy Space Station", R_, {"Hub": (235, 235, 240), "Ring": (190, 195, 205), "Panels": (40, 70, 170),
     "Gold": (230, 175, 60), "Lights": (90, 220, 255), "Stand": (40, 40, 55), "Ship": (250, 250, 250), "ShipRed": (225, 40, 45)},
     neon=("Lights",))
def b_spacestation():
    cyl("Stand", (0, 0, 0.1), 1.0, 0.2, segs=16)
    rod("Stand", (0, 0, 0.2), (0, 0, 1.3), 0.08)
    c = (0, 0, 2.0)
    cyl("Hub", c, 0.35, 1.6, axis='Y', segs=14)
    torus("Ring", c, 1.2, 0.12, rot=(90, 0, 0), seg=28, ring=6)
    for k in range(4):
        a = math.radians(k * 90 + 45)
        rod("Ring", (0.3 * math.cos(a), 0, 2.0 + 0.3 * math.sin(a)), (1.15 * math.cos(a), 0, 2.0 + 1.15 * math.sin(a)), 0.05, segs=6)
    for k in range(10):
        a = math.radians(k * 36)
        sph("Lights", (1.2 * math.cos(a), -0.12, 2.0 + 1.2 * math.sin(a)), 0.05, subdiv=1)
    for s in (1, -1):
        rod("Gold", (0, s * 0.8, 2.0), (0, s * 1.5, 2.0), 0.06)
        for t in (1, -1):
            box("Panels", (t * 0.7, s * 1.35, 2.0), (1.0, 0.3, 0.04), bev=0)
        cyl("Gold", (0, s * 0.9, 2.0), 0.4, 0.15, axis='Y', segs=12)
    cyl("Hub", (0, 0, 2.55), 0.22, 0.4, segs=10)
    sph("Hub", (0, 0, 2.8), 0.22)
    box("Ship", (0.55, -1.25, 2.75), (0.25, 0.6, 0.2), bev=0.06)
    cyl("ShipRed", (0.55, -1.6, 2.75), 0.12, 0.2, axis='Y', segs=8, r2=0.0)
    prism("ShipRed", [(0, 0), (0.3, 0), (0.3, 0.15)], -0.25, 0.25, c=(0.55, -1.15, 2.7))


@toy("RobotTitan", "Robot Titan", R_, {"Armor": (60, 90, 170), "Plates": (220, 225, 235), "Dark": (45, 50, 60),
     "Core": (90, 230, 255), "Eyes": (255, 220, 60), "Gold": (255, 200, 50), "Base": (40, 40, 50)}, neon=("Core", "Eyes"))
def b_robottitan():
    box("Base", (0, 0, 0.1), (2.2, 1.6, 0.2), bev=0.05)
    for s in (1, -1):
        box("Armor", (s * 0.4, -0.05, 0.4), (0.55, 0.9, 0.4), bev=0.08)
        box("Dark", (s * 0.4, 0, 0.9), (0.35, 0.35, 0.7), bev=0.05)
        box("Plates", (s * 0.4, -0.1, 1.15), (0.45, 0.45, 0.45), bev=0.08)
    box("Dark", (0, 0, 1.5), (1.0, 0.6, 0.35), bev=0.06)
    box("Armor", (0, 0, 2.15), (1.6, 0.95, 1.0), bev=0.15)
    box("Plates", (0, -0.45, 2.2), (1.0, 0.1, 0.7), bev=0.06)
    sph("Core", (0, -0.52, 2.2), 0.2)
    torus("Gold", (0, -0.52, 2.2), 0.22, 0.04, rot=(90, 0, 0), seg=14, ring=4)
    for s in (1, -1):
        blob("Plates", (s * 1.0, 0, 2.55), (0.45, 0.5, 0.35), subdiv=1)
        box("Gold", (s * 1.0, 0, 2.95), (0.12, 0.3, 0.35), bev=0.03)
        box("Dark", (s * 1.05, 0, 2.0), (0.3, 0.3, 0.6), bev=0.05)
        box("Armor", (s * 1.05, -0.1, 1.45), (0.42, 0.5, 0.55), bev=0.08)
        for k in range(3):
            box("Dark", (s * 1.05 + (k - 1) * 0.11, -0.3, 1.1), (0.08, 0.15, 0.25), bev=0.02)
    box("Dark", (0, 0, 2.75), (0.3, 0.3, 0.2), bev=0)
    box("Plates", (0, -0.02, 3.1), (0.6, 0.55, 0.5), bev=0.12)
    box("Dark", (0, -0.3, 3.12), (0.45, 0.04, 0.16), bev=0)
    for s in (1, -1):
        box("Eyes", (s * 0.12, -0.33, 3.12), (0.12, 0.03, 0.08), bev=0)
    prism("Gold", [(-0.2, 0), (0.2, 0), (0, 0.35)], -0.04, 0.04, c=(0, -0.1, 3.35), rot=(0, 0, 90))


@toy("CloudCastle", "Cloud Castle", R_, {"Cloud": (250, 252, 255), "Castle": (250, 225, 240), "Roofs": (255, 200, 60),
     "Windows": (130, 160, 255), "Red": (240, 70, 70), "Orange": (255, 160, 40), "Yellow": (255, 230, 60), "Green": (90, 210, 100),
     "Blue": (70, 140, 250), "Purple": (160, 90, 220)}, neon=("Windows",), smooth=("Cloud",))
def b_cloudcastle():
    for p, r in (((0, 0, 0.45), (1.4, 1.2, 0.45)), ((-0.9, -0.4, 0.4), (0.6, 0.55, 0.4)), ((0.95, -0.3, 0.45), (0.65, 0.6, 0.45)),
                 ((0.2, 0.8, 0.4), (0.7, 0.5, 0.4)), ((-0.7, 0.6, 0.35), (0.5, 0.45, 0.35))):
        blob("Cloud", p, r, subdiv=2)
    box("Castle", (0, 0.1, 1.25), (1.4, 1.0, 0.9), bev=0.05)
    for x, h, r in ((-0.75, 2.0, 0.28), (0.75, 2.0, 0.28), (0, 2.6, 0.33)):
        cyl("Castle", (x, 0.1 if x else 0.25, 0.8 + h / 2 - 0.4), r, h - 0.4, segs=12)
        cyl("Roofs", (x, 0.1 if x else 0.25, 0.6 + h + 0.15), r + 0.08, 0.65, segs=12, r2=0.01)
        box("Windows", (x, (0.1 if x else 0.25) - r, 0.6 + h - 0.6), (0.12, 0.04, 0.22), bev=0)
    cyl("Windows", (0, -0.41, 1.15), 0.2, 0.04, axis='Y', segs=12)
    cols = ["Red", "Orange", "Yellow", "Green", "Blue", "Purple"]
    for i, c in enumerate(cols):
        R = 1.6 - i * 0.09
        pts = arc((0, 0.55, 0.6), R, 15, 165, 14)
        path(c, pts, 0.05, segs=5, joints=False)


@toy("UnicornCarriage", "Unicorn Carriage", R_, {"Carriage": (250, 170, 220), "Gold": (255, 205, 60), "Wheels": (255, 205, 60),
     "Window": (190, 230, 255), "Unicorn": (250, 250, 255), "Mane": (190, 120, 240), "Horn": (255, 230, 120), "Hooves": (255, 205, 60),
     "Base": (120, 200, 120)}, neon=("Horn",), smooth=("Carriage", "Unicorn"), glass=("Window",))
def b_unicorncarriage():
    box("Base", (0, 0.1, 0.06), (1.9, 3.6, 0.12), bev=0.04)
    blob("Carriage", (0, 0.85, 1.35), (0.65, 0.75, 0.75), subdiv=3)
    for s in (1, -1):
        cyl("Window", (s * 0.62, 0.85, 1.4), 0.25, 0.04, axis='X', segs=14)
        torus("Gold", (s * 0.63, 0.85, 1.4), 0.25, 0.04, rot=(0, 90, 0), seg=14, ring=4)
        for y in (0.35, 1.35):
            cyl("Wheels", (s * 0.7, y, 0.42), 0.32, 0.08, axis='X', segs=14)
            cyl("Gold", (s * 0.72, y, 0.42), 0.08, 0.12, axis='X', segs=8)
        rod("Gold", (s * 0.2, 0.3, 0.9), (s * 0.25, -0.6, 0.95), 0.03)
    sph("Gold", (0, 0.85, 2.15), 0.12)
    rod("Gold", (0, 0.85, 2.2), (0, 0.85, 2.45), 0.03)
    # unicorn
    u = (0, -0.85, 0)
    blob("Unicorn", (0, -0.9, 1.0), (0.3, 0.6, 0.3), subdiv=2)
    for sx in (1, -1):
        for y in (-1.3, -0.5):
            rod("Unicorn", (sx * 0.15, y, 0.85), (sx * 0.15, y, 0.2), 0.07, segs=6)
            cyl("Hooves", (sx * 0.15, y, 0.18), 0.08, 0.1, segs=6)
    rod("Unicorn", (0, -1.3, 1.15), (0, -1.5, 1.6), 0.15, segs=8)
    blob("Unicorn", (0, -1.6, 1.7), (0.17, 0.3, 0.18), rot=(-20, 0, 0), subdiv=2)
    cyl("Horn", (0, -1.7, 2.05), 0.06, 0.4, segs=8, r2=0.0, rot=(-20, 0, 0))
    for k in range(5):
        sph("Mane", (0, -1.35 - k * 0.05 + 0.2, 1.75 - k * 0.15), 0.09, subdiv=1)
    rod("Mane", (0, -0.35, 1.05), (0, -0.1, 0.6), 0.08, segs=6, r2=0.02)
    for s in (1, -1):
        sph("Mane", (s * 0.1, -1.7, 1.85), 0.04, subdiv=1)


@toy("AuroraLamp", "Aurora Lamp", R_, {"Base": (40, 40, 60), "Crystal": (200, 235, 255), "Green": (80, 255, 170),
     "Purple": (190, 110, 255), "Pink": (255, 110, 200), "Stars": (255, 250, 200), "Gold": (255, 205, 60)},
     neon=("Green", "Purple", "Pink", "Stars"), glass=("Crystal",))
def b_auroralamp():
    cyl("Base", (0, 0, 0.2), 1.0, 0.4, segs=8, r2=0.85)
    torus("Gold", (0, 0, 0.4), 0.85, 0.04, seg=16, ring=4)
    cyl("Crystal", (0, 0, 1.6), 0.35, 2.4, segs=6, r2=0.2)
    cyl("Crystal", (0, 0, 3.0), 0.2, 0.4, segs=6, r2=0.0)
    for k, c in enumerate(("Green", "Purple", "Pink")):
        pts = []
        for i in range(10):
            t = i / 9
            a = t * 2 * math.pi * 0.9 + k * 2.1
            r = 0.55 + 0.25 * math.sin(t * 6 + k)
            pts.append((r * math.cos(a), r * math.sin(a), 0.6 + t * 2.2))
        for i in range(9):
            bar(c, pts[i], pts[i + 1], 0.04, 0.3)
    for k in range(10):
        a = math.radians(k * 37)
        sph("Stars", (0.9 * math.cos(a), 0.9 * math.sin(a), 0.8 + (k % 5) * 0.5), 0.05, subdiv=1)


@toy("MermaidAquarium", "Mermaid Aquarium", R_, {"Tank": (200, 235, 255), "Frame": (255, 200, 60), "Sand": (240, 210, 150),
     "Weed": (60, 190, 110), "Tail": (60, 200, 190), "Skin": (250, 205, 170), "Hair": (240, 90, 120), "Bubbles": (220, 245, 255),
     "Castle": (250, 160, 200), "Shell": (255, 180, 150)}, glass=("Tank",), smooth=("Tail",))
def b_mermaidaquarium():
    box("Frame", (0, 0, 0.12), (3.0, 1.8, 0.24), bev=0.05)
    box("Sand", (0, 0, 0.32), (2.8, 1.6, 0.16), bev=0.03)
    box("Tank", (0, 0, 1.4), (2.8, 1.6, 2.2), bev=0.02)
    box("Frame", (0, 0, 2.55), (3.0, 1.8, 0.12), bev=0.04)
    for x in (-1.0, -0.7, 1.1):
        path("Weed", [(x, 0.3, 0.4), (x + 0.1, 0.35, 0.9), (x - 0.05, 0.3, 1.4), (x + 0.05, 0.35, 1.8)], 0.06, segs=5)
    cyl("Castle", (0.75, 0.3, 0.8), 0.3, 0.8, segs=8)
    cyl("Castle", (0.75, 0.3, 1.35), 0.35, 0.3, segs=8, r2=0.02)
    cyl("Castle", (1.1, 0.45, 0.65), 0.18, 0.5, segs=8)
    blob("Tail", (-0.1, 0, 1.1), (0.2, 0.2, 0.45), subdiv=2)
    rod("Tail", (-0.1, 0, 0.7), (0.15, 0, 0.5), 0.12, segs=8, r2=0.05)
    prism("Tail", [(0, 0), (0.3, 0.2), (0.35, -0.15)], -0.15, 0.15, c=(0.15, 0, 0.5), rot=(0, 90, 0))
    blob("Skin", (-0.1, 0, 1.65), (0.18, 0.15, 0.25), subdiv=2)
    sph("Skin", (-0.1, 0, 2.0), 0.17)
    blob("Hair", (-0.1, 0.06, 2.0), (0.2, 0.17, 0.25), subdiv=2)
    for s in (1, -1):
        sph("Shell", (-0.1 + s * 0.08, -0.13, 1.65), 0.06, subdiv=1)
        rod("Skin", (-0.1 + s * 0.17, 0, 1.75), (-0.1 + s * 0.4, -0.05, 1.95), 0.04, segs=5)
    for p in ((-0.3, -0.2, 2.25), (-0.2, -0.3, 2.4), (0.6, 0.2, 1.8), (0.65, 0.1, 2.1), (-1.0, 0.0, 2.2)):
        sph("Bubbles", p, 0.06, subdiv=1)
    sph("Shell", (-0.6, -0.4, 0.45), 0.12, subdiv=1)
