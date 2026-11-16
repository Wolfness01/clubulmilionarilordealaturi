# New Rare toys (roster 110-122). Front = Blender -Y. Sizes are auto-scaled by build_new_toys.py.
R_ = "Rare"


@toy("MagicDrawingBoard", "Magic Drawing Board", R_, {"Frame": (215, 35, 40), "Screen": (190, 192, 185),
     "Knobs": (250, 250, 250), "Lines": (60, 60, 65), "Stand": (60, 60, 70), "Gold": (255, 200, 50)})
def b_magicdrawingboard():
    def R(c): return c
    tilt = (-12, 0, 0)
    box("Stand", (0, 0.35, 0.08), (2.2, 1.0, 0.16), bev=0.05)
    box("Stand", (0, 0.55, 0.7), (0.2, 0.15, 1.2), (20, 0, 0), bev=0.03)
    box("Frame", (0, 0, 1.25), (2.6, 0.32, 2.0), tilt, bev=0.15)
    box("Screen", (0, -0.17, 1.38), (2.0, 0.04, 1.4), tilt, bev=0)
    box("Gold", (0, -0.18, 2.12), (0.8, 0.03, 0.14), tilt, bev=0)
    for s in (1, -1):
        cyl("Knobs", (s * 1.0, -0.2, 0.47), 0.17, 0.14, axis='Y', segs=14)
    # a squiggly house drawing
    for a, b in [((-0.5, 1.0), (-0.5, 1.5)), ((-0.5, 1.5), (0.5, 1.5)), ((0.5, 1.5), (0.5, 1.0)), ((-0.5, 1.0), (0.5, 1.0)),
                 ((-0.6, 1.5), (0, 1.9)), ((0, 1.9), (0.6, 1.5)), ((-0.1, 1.0), (-0.1, 1.3)), ((0.1, 1.0), (0.1, 1.3)),
                 ((-0.1, 1.3), (0.1, 1.3))]:
        za, zb = a[1], b[1]
        ya, yb = -0.2 - (za - 1.25) * 0.21, -0.2 - (zb - 1.25) * 0.21
        bar("Lines", (a[0], ya, za), (b[0], yb, zb), 0.035)


@toy("ToyTeaSet", "Toy Tea Set", R_, {"Tray": (190, 140, 90), "Pot": (250, 250, 250), "Pattern": (240, 110, 170),
     "Cups": (130, 200, 240), "Saucer": (250, 250, 250), "Tea": (150, 90, 50)}, smooth=("Pot",))
def b_toyteaset():
    box("Tray", (0, 0, 0.07), (3.0, 2.0, 0.14), bev=0.05)
    for s in (1, -1):
        box("Tray", (s * 1.45, 0, 0.22), (0.1, 2.0, 0.22), bev=0.03)
        box("Tray", (0, s * 0.95, 0.22), (3.0, 0.1, 0.22), bev=0.03)
    lathe("Pot", [(0.3, 0.14), (0.62, 0.35), (0.72, 0.7), (0.62, 1.05), (0.35, 1.2), (0.32, 1.25)], (0.35, 0.2, 0))
    torus("Pattern", (0.35, 0.2, 0.7), 0.72, 0.05, seg=20, ring=4)
    cyl("Pot", (0.35, 0.2, 1.3), 0.36, 0.1, segs=14)
    sph("Pattern", (0.35, 0.2, 1.42), 0.11)
    rod("Pot", (-0.2, 0.2, 0.55), (-0.65, 0.2, 1.05), 0.09, segs=8, r2=0.06)
    torus("Pot", (1.08, 0.2, 0.75), 0.25, 0.06, rot=(90, 0, 0), seg=12, ring=4)
    for x, y in ((-0.85, -0.45), (0.3, -0.62)):
        cyl("Saucer", (x, y, 0.18), 0.38, 0.06, segs=16)
        lathe("Cups", [(0.14, 0.2), (0.26, 0.28), (0.3, 0.5), (0.3, 0.52)], (x, y, 0))
        cyl("Tea", (x, y, 0.47), 0.27, 0.04, segs=14)
        torus("Cups", (x + 0.33, y, 0.37), 0.1, 0.035, rot=(90, 0, 0), seg=8, ring=4)


@toy("PaddleBall", "Paddle Ball", R_, {"Paddle": (205, 160, 100), "Face": (40, 120, 220), "String": (250, 250, 250),
     "Ball": (220, 40, 45), "Stand": (60, 60, 70)}, smooth=("Ball",))
def b_paddleball():
    box("Stand", (0, 0, 0.08), (1.4, 1.0, 0.16), bev=0.05)
    box("Paddle", (0, 0, 0.6), (0.24, 0.16, 1.0), bev=0.05)
    blob("Paddle", (0, 0, 1.75), (0.85, 0.1, 0.95), subdiv=3)
    blob("Face", (0, -0.06, 1.75), (0.72, 0.06, 0.8), subdiv=3)
    sph("String", (0, -0.12, 1.75), 0.05, subdiv=1)
    path("String", [(0, -0.12, 1.75), (0.2, -0.4, 2.1), (0.45, -0.6, 2.6), (0.6, -0.75, 2.9)], 0.025, segs=5)
    sph("Ball", (0.65, -0.8, 3.05), 0.2)


@toy("ToyXylophone", "Toy Xylophone", R_, {"Frame": (205, 160, 100), "Red": (230, 45, 50), "Orange": (255, 140, 30),
     "Yellow": (255, 210, 40), "Green": (70, 190, 80), "Teal": (40, 190, 190), "Blue": (50, 110, 230),
     "Purple": (150, 70, 210), "Pink": (250, 110, 180), "Mallet": (250, 250, 250), "Wheels": (220, 40, 45)})
def b_toyxylophone():
    cols = ["Red", "Orange", "Yellow", "Green", "Teal", "Blue", "Purple", "Pink"]
    for s in (1, -1):
        bar("Frame", (-1.5, s * 0.75, 0.45), (1.5, s * 0.45, 0.45), 0.16, 0.16, bev=0.03)
        wheel("Wheels", "Mallet", (-1.2, s * 0.85, 0.22), 0.22, 0.12, axis='Y')
        wheel("Wheels", "Mallet", (1.2, s * 0.6, 0.22), 0.22, 0.12, axis='Y')
    for i, c in enumerate(cols):
        x = -1.3 + i * 0.37
        L = 1.75 - i * 0.09
        box(c, (x, 0, 0.6), (0.3, L, 0.12), bev=0.03)
        for s in (1, -1):
            cyl("Mallet", (x, s * (L / 2 - 0.12), 0.67), 0.03, 0.04, segs=6)
    for s in (1, -1):
        rod("Frame", (-0.4 * s, -1.2, 0.75), (0.7 * s, -0.2, 0.75), 0.04)
        sph("Red", (-0.4 * s, -1.2, 0.75), 0.13)


@toy("Kaleidoscope", "Kaleidoscope", R_, {"Tube": (130, 60, 200), "Bands": (255, 205, 40), "Prism": (90, 220, 240),
     "Gems": (250, 110, 190), "Stand": (60, 60, 70), "Eye": (40, 40, 45)}, smooth=("Tube",))
def b_kaleidoscope():
    cyl("Stand", (0, 0, 0.08), 0.8, 0.16, segs=18)
    rod("Stand", (0, 0, 0.16), (0, 0.1, 1.0), 0.08)
    a, b = (0, 1.1, 0.75), (0, -1.0, 1.85)
    rod("Tube", a, b, 0.32, segs=16)
    for t in (0.15, 0.5, 0.85):
        p = tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
        q = tuple(a[i] + (b[i] - a[i]) * (t + 0.04) for i in range(3))
        rod("Bands", p, q, 0.34, segs=16)
    e = tuple(a[i] + (b[i] - a[i]) * 1.12 for i in range(3))
    rod("Prism", b, e, 0.42, segs=8)
    rod("Eye", a, tuple(a[i] - (b[i] - a[i]) * 0.06 for i in range(3)), 0.2, segs=12)
    for k in range(6):
        ang = math.radians(k * 60)
        sph("Gems", (e[0] + 0.25 * math.cos(ang), e[1] - 0.05, e[2] + 0.25 * math.sin(ang) * 0.9), 0.08, subdiv=1)


@toy("SlimeJar", "Slime Jar", R_, {"Jar": (200, 235, 255), "Slime": (90, 230, 80), "Lid": (150, 70, 210),
     "Bubbles": (190, 255, 160), "Label": (255, 205, 40)}, glass=("Jar",), smooth=("Slime",))
def b_slimejar():
    lathe("Jar", [(0.7, 0.0), (0.78, 0.1), (0.8, 1.6), (0.6, 1.8), (0.55, 1.95)], segs=18)
    blob("Slime", (0, 0, 0.95), (0.74, 0.74, 0.9), subdiv=3)
    blob("Slime", (0, 0, 2.0), (0.62, 0.62, 0.25), subdiv=2)
    for x, y, l in ((0.5, -0.3, 0.7), (-0.45, -0.35, 0.5), (0.1, -0.55, 0.9)):
        rod("Slime", (x, y, 1.95), (x * 1.3, y * 1.4, 1.95 - l), 0.12, segs=8, r2=0.05)
        sph("Slime", (x * 1.3, y * 1.4, 1.95 - l), 0.11)
    box("Label", (0, -0.8, 0.9), (0.9, 0.04, 0.5), bev=0)
    cyl("Lid", (1.05, -0.2, 0.22), 0.6, 0.18, segs=18, rot=(0, 75, 20))
    for p in ((0.2, -0.2, 2.25), (-0.15, 0.1, 2.3), (0.05, 0.25, 2.2)):
        sph("Bubbles", p, 0.1, subdiv=1)


@toy("ToyPoliceCar", "Toy Police Car", R_, {"Body": (40, 60, 120), "White": (250, 250, 250), "Wheels": (35, 35, 40),
     "Hubs": (200, 200, 205), "Glass": (150, 210, 245), "SirenRed": (255, 40, 40), "SirenBlue": (40, 120, 255),
     "Lights": (255, 240, 170)}, neon=("SirenRed", "SirenBlue"), glass=("Glass",))
def b_toypolicecar():
    box("Body", (0, 0, 0.6), (1.5, 3.0, 0.55), bev=0.15)
    box("White", (0, 0, 0.62), (1.53, 1.3, 0.5), bev=0.12)
    box("Body", (0, 0.1, 1.08), (1.3, 1.5, 0.5), bev=0.15)
    box("Glass", (0, -0.62, 1.08), (1.15, 0.06, 0.38), (-25, 0, 0), bev=0)
    box("Glass", (0, 0.85, 1.08), (1.15, 0.06, 0.35), (25, 0, 0), bev=0)
    for s in (1, -1):
        box("Glass", (s * 0.66, 0.1, 1.1), (0.04, 1.2, 0.32), bev=0)
        for y in (-0.95, 0.95):
            wheel("Wheels", "Hubs", (s * 0.72, y, 0.32), 0.32, 0.25)
        box("Lights", (s * 0.5, -1.51, 0.65), (0.3, 0.04, 0.16), bev=0)
    box("White", (0, 0.1, 1.35), (0.9, 0.3, 0.06), bev=0)
    box("SirenRed", (-0.24, 0.1, 1.46), (0.42, 0.3, 0.18), bev=0.05)
    box("SirenBlue", (0.24, 0.1, 1.46), (0.42, 0.3, 0.18), bev=0.05)
    box("White", (0, -1.55, 0.4), (1.4, 0.1, 0.18), bev=0.04)


@toy("DoctorKit", "Doctor Kit", R_, {"Bag": (230, 230, 235), "Cross": (225, 40, 45), "Handle": (60, 60, 70),
     "Steth": (40, 120, 220), "Metal": (190, 195, 205), "Thermo": (250, 250, 250)}, smooth=("Bag",))
def b_doctorkit():
    box("Bag", (0, 0, 0.75), (2.4, 1.2, 1.5), bev=0.2)
    blob("Bag", (0, 0, 1.45), (1.2, 0.6, 0.25), subdiv=2)
    box("Handle", (0, 0, 1.55), (2.45, 1.22, 0.1), bev=0.03)
    for s in (1, -1):
        box("Handle", (s * 0.4, 0, 1.85), (0.12, 0.14, 0.5), bev=0.03)
        box("Metal", (s * 0.35, -0.61, 1.25), (0.18, 0.06, 0.22), bev=0.02)
    box("Handle", (0, 0, 2.08), (0.92, 0.14, 0.12), bev=0.04)
    box("Cross", (0, -0.62, 0.75), (0.75, 0.05, 0.25), bev=0)
    box("Cross", (0, -0.62, 0.75), (0.25, 0.05, 0.75), bev=0)
    path("Steth", [(-1.0, -0.6, 1.55), (-1.25, -0.7, 1.1), (-1.25, -0.75, 0.6), (-1.0, -0.85, 0.25)], 0.05)
    path("Steth", [(-0.6, -0.55, 1.55), (-1.25, -0.7, 1.1)], 0.05)
    cyl("Metal", (-0.95, -0.9, 0.18), 0.2, 0.1, segs=14)
    rod("Thermo", (0.6, -0.9, 0.08), (1.4, -0.7, 0.08), 0.06)
    sph("Cross", (1.4, -0.7, 0.08), 0.08)


@toy("StackingRings", "Stacking Rings", R_, {"Base": (255, 205, 40), "Pole": (205, 160, 100), "Red": (230, 45, 50),
     "Orange": (255, 140, 30), "Green": (70, 190, 80), "Blue": (50, 110, 230), "Purple": (150, 70, 210),
     "Top": (250, 110, 180)}, smooth=("Red", "Orange", "Green", "Blue", "Purple", "Top"))
def b_stackingrings():
    cyl("Base", (0, 0, 0.15), 1.0, 0.3, segs=20)
    cyl("Pole", (0, 0, 1.3), 0.15, 2.2, segs=10)
    z = 0.48
    for i, c in enumerate(["Red", "Orange", "Green", "Blue", "Purple"]):
        R = 0.85 - i * 0.12
        r = 0.2 - i * 0.015
        torus(c, (0, 0, z), R - r, r, seg=20, ring=8)
        z += 2 * r + 0.01
    blob("Top", (0, 0, z + 0.25), (0.35, 0.35, 0.3), subdiv=3)


@toy("SuctionBow", "Suction-Cup Bow", R_, {"Bow": (40, 160, 80), "Grip": (255, 205, 40), "String": (250, 250, 250),
     "Arrow": (40, 110, 230), "Cup": (230, 40, 45), "Feathers": (255, 140, 30), "Stand": (60, 60, 70)})
def b_suctionbow():
    box("Stand", (0, 0, 0.08), (1.4, 1.2, 0.16), bev=0.05)
    rod("Stand", (0, 0.2, 0.16), (0, 0.2, 0.7), 0.07)
    pts = [(0, 0.2 - 0.45 * math.cos(math.radians(a)), 1.6 + 1.2 * math.sin(math.radians(a))) for a in range(-90, 91, 15)]
    path("Bow", pts, 0.08)
    box("Grip", (0, -0.25, 1.6), (0.2, 0.22, 0.45), bev=0.05)
    rod("String", pts[0], (0, 0.75, 1.6), 0.02, segs=5)
    rod("String", pts[-1], (0, 0.75, 1.6), 0.02, segs=5)
    rod("Arrow", (0, 0.8, 1.6), (0, -1.2, 1.6), 0.05, segs=8)
    cyl("Cup", (0, -1.25, 1.6), 0.08, 0.15, axis='Y', segs=12, r2=0.22)
    for s in (1, -1):
        prism("Feathers", [(0.55, 0), (0.85, 0), (0.95, 0.22), (0.62, 0.1)], -0.015, 0.015, c=(0, 0, 1.6), rot=(s * 90 - 90, 0, 0))


@toy("FoxPlush", "Fox Plush", R_, {"Fur": (240, 120, 40), "White": (250, 245, 235), "Dark": (60, 45, 40),
     "Eyes": (30, 30, 35)}, smooth=("Fur", "White"))
def b_foxplush():
    blob("Fur", (0, 0.1, 0.75), (0.75, 0.7, 0.75), subdiv=3)
    blob("White", (0, -0.35, 0.7), (0.48, 0.35, 0.55), subdiv=2)
    blob("Fur", (0, -0.05, 1.75), (0.6, 0.55, 0.52), subdiv=3)
    cyl("White", (0, -0.55, 1.62), 0.3, 0.45, axis='Y', segs=12, r2=0.08)
    sph("Dark", (0, -0.8, 1.64), 0.08)
    for s in (1, -1):
        cyl("Fur", (s * 0.35, 0, 2.3), 0.22, 0.55, segs=4, r2=0.01, rot=(0, -s * 15, 45))
        cyl("Dark", (s * 0.42, -0.02, 2.55), 0.08, 0.15, segs=4, r2=0.01, rot=(0, -s * 15, 45))
        sph("Eyes", (s * 0.22, -0.5, 1.85), 0.08)
        blob("Fur", (s * 0.35, -0.55, 0.2), (0.2, 0.25, 0.18), subdiv=2)
        blob("Dark", (s * 0.6, -0.15, 0.9), (0.15, 0.15, 0.35), subdiv=2)
    blob("Fur", (0.75, 0.75, 0.6), (0.38, 0.75, 0.35), rot=(0, 0, 35), subdiv=2)
    sph("White", (1.15, 1.25, 0.65), 0.28)


@toy("MarbleRun", "Marble Run", R_, {"Base": (40, 110, 220), "Ramps": (255, 205, 40), "Rails": (230, 45, 50),
     "Posts": (250, 250, 250), "Marbles": (90, 220, 120), "Marble2": (250, 110, 190)})
def b_marblerun():
    box("Base", (0, 0, 0.1), (2.4, 1.4, 0.2), bev=0.05)
    for s in (1, -1):
        cyl("Posts", (s * 1.0, 0.3, 1.55), 0.08, 2.7, segs=8)
    levels = [(2.6, 1), (1.85, -1), (1.1, 1), (0.45, -1)]
    for z, d in levels:
        a, b = (-1.0 * d, 0.3, z + 0.18), (1.0 * d, 0.3, z - 0.18)
        bar("Ramps", (a[0], 0.3, a[2]), (b[0], 0.3, b[2]), 0.3, 0.06)
        for oy in (-0.17, 0.17):
            bar("Rails", (a[0], 0.3 + oy, a[2] + 0.08), (b[0], 0.3 + oy, b[2] + 0.08), 0.04, 0.12)
    sph("Marbles", (-0.6, 0.3, 2.82), 0.14)
    sph("Marble2", (0.2, 0.3, 1.97), 0.14)
    sph("Marbles", (-0.3, 0.3, 1.2), 0.14)
    box("Ramps", (0.6, -0.4, 0.28), (0.8, 0.5, 0.16), bev=0.04)
    sph("Marble2", (0.5, -0.4, 0.48), 0.14)
    sph("Marbles", (0.78, -0.35, 0.48), 0.14)


@toy("ToyTractor", "Toy Tractor", R_, {"Body": (60, 170, 70), "Hubs": (255, 205, 40), "Tires": (40, 40, 45),
     "Cab": (60, 170, 70), "Roof": (250, 250, 250), "Glass": (160, 215, 245), "Pipe": (90, 90, 95), "Grill": (40, 40, 45)},
     glass=("Glass",))
def b_toytractor():
    box("Body", (0, -0.6, 0.85), (1.0, 1.6, 0.7), bev=0.12)
    box("Grill", (0, -1.42, 0.85), (0.8, 0.06, 0.5), bev=0)
    box("Body", (0, 0.4, 0.75), (1.2, 1.0, 0.6), bev=0.1)
    for s in (1, -1):
        cyl("Tires", (s * 0.85, 0.55, 0.75), 0.75, 0.45, axis='X', segs=18)
        cyl("Hubs", (s * 1.09, 0.55, 0.75), 0.4, 0.05, axis='X', segs=14)
        cyl("Tires", (s * 0.6, -1.0, 0.42), 0.42, 0.3, axis='X', segs=14)
        cyl("Hubs", (s * 0.76, -1.0, 0.42), 0.22, 0.04, axis='X', segs=10)
        for y in (0.1, 0.8):
            box("Cab", (s * 0.5, y, 1.6), (0.08, 0.08, 1.0), bev=0)
    box("Glass", (0, 0.1, 1.6), (0.92, 0.04, 0.8), bev=0)
    box("Roof", (0, 0.45, 2.15), (1.2, 1.0, 0.12), bev=0.04)
    cyl("Pipe", (0.3, -1.0, 1.55), 0.08, 0.7, segs=8)
    cyl("Pipe", (0.3, -1.0, 1.95), 0.12, 0.12, segs=8)
    box("Cab", (0, 0.45, 1.25), (0.5, 0.4, 0.3), bev=0.06)
