# New Mythic toys (roster 146-156). Front = Blender -Y. Sizes are auto-scaled by build_new_toys.py.
R_ = "Mythic"


@toy("MiniRollerCoaster", "Mini Roller Coaster", R_, {"Track": (225, 40, 45), "Supports": (250, 250, 250), "Base": (80, 170, 80),
     "Car": (255, 205, 40), "Seats": (40, 110, 220), "Wheels": (40, 40, 45)})
def b_minirollercoaster():
    box("Base", (0, 0, 0.08), (3.2, 2.4, 0.16), bev=0.05)
    pts = []
    N = 28
    for i in range(N + 1):
        t = 2 * math.pi * i / N
        x, y = 1.3 * math.cos(t), 0.9 * math.sin(t)
        z = 1.0 + 0.9 * math.sin(2 * t + 0.6) + 0.5 * math.cos(t)
        pts.append((x, y, max(z, 0.45)))
    for i in range(N):
        a, b = pts[i], pts[i + 1]
        for o in (-0.12, 0.12):
            ang = math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2
            ox, oy = o * math.cos(ang), o * math.sin(ang)
            rod("Track", (a[0] + ox, a[1] + oy, a[2]), (b[0] + ox, b[1] + oy, b[2]), 0.035, segs=5)
        if i % 2 == 0:
            rod("Supports", (a[0], a[1], 0.16), (a[0], a[1], a[2] - 0.05), 0.04, segs=6)
            ang = math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2
            bar("Supports", (a[0] + 0.15 * math.cos(ang), a[1] + 0.15 * math.sin(ang), a[2] - 0.04),
                (a[0] - 0.15 * math.cos(ang), a[1] - 0.15 * math.sin(ang), a[2] - 0.04), 0.05)
    k = max(range(N), key=lambda i: pts[i][2])
    for j, part in ((k - 1, "Car"), (k + 1, "Car")):
        a, b = pts[j], pts[j + 1]
        L, mid, rot = _orient(a, b)
        box(part, (mid[0], mid[1], mid[2] + 0.17), (0.35, 0.3, 0.22), rot, bev=0.05)
        box("Seats", (mid[0], mid[1], mid[2] + 0.3), (0.15, 0.25, 0.12), rot, bev=0.03)


@toy("PopcornMachine", "Popcorn Machine", R_, {"Cart": (225, 40, 45), "Gold": (255, 200, 50), "Glass": (210, 235, 250),
     "Popcorn": (255, 245, 200), "Kettle": (190, 195, 205), "Wheels": (40, 40, 45), "Sign": (255, 240, 150)},
     neon=("Sign",), glass=("Glass",), smooth=("Popcorn",))
def b_popcornmachine():
    box("Cart", (0, 0, 0.75), (1.6, 1.3, 1.0), bev=0.08)
    for s in (1, -1):
        cyl("Wheels", (s * 0.85, -0.35, 0.3), 0.3, 0.12, axis='X', segs=14)
        cyl("Gold", (s * 0.92, -0.35, 0.3), 0.14, 0.04, axis='X', segs=10)
        box("Gold", (s * 0.75, 0.6, 0.15), (0.12, 0.12, 0.3), bev=0)
    box("Gold", (0, -0.66, 0.75), (1.2, 0.04, 0.4), bev=0)
    box("Cart", (0, 0, 1.3), (1.65, 1.35, 0.1), bev=0.03)
    box("Glass", (0, 0, 2.0), (1.5, 1.2, 1.3), bev=0)
    for sx in (1, -1):
        for sy in (1, -1):
            box("Gold", (sx * 0.75, sy * 0.6, 2.0), (0.08, 0.08, 1.35), bev=0)
    import random as _r
    _r.seed(4)
    for i in range(30):
        sph("Popcorn", (_r.uniform(-0.6, 0.6), _r.uniform(-0.5, 0.5), 1.42 + _r.uniform(0, 0.35) * (1 - abs(i % 5 - 2) / 3)), 0.11, subdiv=1)
    cyl("Kettle", (0, 0, 2.3), 0.3, 0.3, segs=14)
    rod("Kettle", (0, 0, 2.45), (0, 0, 2.65), 0.04)
    box("Cart", (0, 0, 2.75), (1.7, 1.4, 0.14), bev=0.04)
    cyl("Cart", (0, 0, 2.95), 0.85, 0.3, segs=4, r2=0.2, rot=(0, 0, 45))
    box("Sign", (0, -0.62, 3.2), (1.1, 0.06, 0.32), bev=0.03)


@toy("DJTurntable", "DJ Turntable", R_, {"Deck": (40, 40, 50), "Platter": (190, 195, 205), "Vinyl": (25, 25, 30),
     "Label": (255, 60, 150), "Arm": (220, 220, 225), "Sliders": (60, 255, 200), "Knobs": (255, 205, 40),
     "Phones": (225, 40, 45), "Band": (60, 60, 70)}, neon=("Sliders", "Label"))
def b_djturntable():
    box("Deck", (0, 0, 0.3), (3.2, 1.6, 0.6), bev=0.08)
    for s in (1, -1):
        x = s * 1.0
        cyl("Platter", (x, 0, 0.62), 0.65, 0.06, segs=24)
        cyl("Vinyl", (x, 0, 0.67), 0.6, 0.04, segs=24)
        cyl("Label", (x, 0, 0.7), 0.2, 0.02, segs=16)
        cyl("Arm", (x + s * 0.55, 0.55, 0.7), 0.08, 0.15, segs=10)
        bar("Arm", (x + s * 0.55, 0.55, 0.78), (x + s * 0.2, -0.1, 0.74), 0.04)
    box("Deck", (0, 0, 0.66), (0.6, 1.4, 0.12), bev=0.03)
    for i in range(3):
        box("Sliders", (-0.18 + i * 0.18, -0.25, 0.73), (0.05, 0.4, 0.02), bev=0)
        box("Knobs", (-0.18 + i * 0.18, -0.25 + (i - 1) * 0.1, 0.77), (0.1, 0.06, 0.06), bev=0.01)
        cyl("Knobs", (-0.18 + i * 0.18, 0.35, 0.76), 0.06, 0.08, segs=8)
    for s in (1, -1):
        blob("Phones", (s * 0.42, 0.2, 1.2), (0.1, 0.25, 0.25), subdiv=2)
    pts = arc((0, 0.2, 1.25), 0.42, 0, 180, 10)
    path("Band", pts, 0.05, segs=6)


@toy("RobotSpider", "Robot Spider", R_, {"Body": (60, 65, 80), "Plates": (170, 175, 190), "Eyes": (255, 40, 60),
     "Legs": (90, 95, 110), "Joints": (255, 140, 30)}, neon=("Eyes",))
def b_robotspider():
    blob("Body", (0, 0.35, 1.0), (0.75, 0.9, 0.55), subdiv=2)
    blob("Plates", (0, 0.35, 1.25), (0.6, 0.75, 0.35), subdiv=2)
    blob("Body", (0, -0.55, 0.95), (0.45, 0.4, 0.35), subdiv=2)
    for i, (dx, dz) in enumerate(((-0.15, 1.05), (0.15, 1.05), (-0.28, 0.92), (0.28, 0.92))):
        sph("Eyes", (dx, -0.9, dz), 0.08 if i < 2 else 0.06, subdiv=1)
    for s in (1, -1):
        for k, a in enumerate((-50, -15, 20, 55)):
            ang = math.radians(a)
            hip = (s * 0.4, 0.1 + 0.3 * math.sin(ang), 0.95)
            knee = (s * 1.15, 0.1 + 1.0 * math.sin(ang), 1.55)
            foot = (s * 1.55, 0.1 + 1.35 * math.sin(ang), 0.05)
            rod("Legs", hip, knee, 0.07, segs=6)
            rod("Legs", knee, foot, 0.06, segs=6, r2=0.03)
            sph("Joints", knee, 0.11, subdiv=1)


@toy("KnightArmor", "Knight Armor Set", R_, {"Steel": (200, 205, 215), "Dark": (60, 60, 70), "Plume": (225, 40, 45),
     "Gold": (255, 200, 50), "Shield": (40, 90, 200), "Wood": (130, 85, 50), "Base": (90, 90, 100)})
def b_knightarmor():
    box("Base", (0, 0, 0.1), (1.6, 1.4, 0.2), bev=0.05)
    rod("Wood", (0, 0.1, 0.2), (0, 0.1, 1.2), 0.08)
    lathe("Steel", [(0.35, 1.0), (0.55, 1.3), (0.6, 1.9), (0.5, 2.25), (0.35, 2.35)], (0, 0, 0))
    box("Gold", (0, -0.55, 1.95), (0.1, 0.06, 0.6), bev=0)
    for s in (1, -1):
        blob("Steel", (s * 0.65, 0, 2.25), (0.28, 0.3, 0.2), subdiv=2)
    blob("Steel", (0, 0, 2.8), (0.32, 0.36, 0.4), subdiv=2)
    for z in (2.8, 2.9):
        box("Dark", (0, -0.34, z), (0.4, 0.04, 0.04), bev=0)
    for k in range(5):
        sph("Plume", (0, 0.05 + k * 0.08, 3.25 - k * 0.07), 0.12, subdiv=1)
    prism("Shield", [(-0.5, 0.4), (0.5, 0.4), (0.5, -0.1), (0, -0.55), (-0.5, -0.1)], -0.05, 0.05, c=(0.95, -0.3, 1.2),
          rot=(0, 0, 90))
    star("Gold", (0.95, -0.37, 1.25), 0.25, 0.11, 0.04)
    rod("Steel", (-0.95, -0.3, 0.3), (-0.95, -0.3, 2.3), 0.05, segs=6)
    box("Gold", (-0.95, -0.3, 0.75), (0.45, 0.1, 0.08), bev=0.02)
    rod("Wood", (-0.95, -0.3, 0.3), (-0.95, -0.3, 0.7), 0.07, segs=6)


@toy("ToyHovercraft", "Toy Hovercraft", R_, {"Skirt": (40, 40, 45), "Deck": (255, 140, 30), "Cabin": (250, 250, 250),
     "Glass": (130, 200, 245), "Fans": (60, 60, 70), "Guards": (40, 110, 220), "Rudders": (225, 40, 45)}, glass=("Glass",))
def b_toyhovercraft():
    for i in range(14):
        a0 = 2 * math.pi * i / 14
        pass
    blob("Skirt", (0, 0, 0.35), (1.2, 1.7, 0.35), subdiv=2)
    box("Deck", (0, 0, 0.7), (2.0, 3.0, 0.25), bev=0.12)
    box("Cabin", (0, -0.4, 1.1), (1.3, 1.4, 0.6), bev=0.15)
    box("Glass", (0, -1.1, 1.15), (1.1, 0.06, 0.35), (-20, 0, 0), bev=0)
    for s in (1, -1):
        box("Glass", (s * 0.66, -0.4, 1.15), (0.04, 1.0, 0.3), bev=0)
        torus("Guards", (s * 0.5, 1.1, 1.45), 0.42, 0.08, rot=(90, 0, 0), seg=16, ring=5)
        box("Fans", (s * 0.5, 1.1, 1.45), (0.7, 0.04, 0.12), (0, 30 * s, 0), bev=0)
        box("Fans", (s * 0.5, 1.1, 1.45), (0.12, 0.04, 0.7), (0, 30 * s, 0), bev=0)
        sph("Fans", (s * 0.5, 1.12, 1.45), 0.1, subdiv=1)
        box("Guards", (s * 0.5, 1.1, 0.95), (0.12, 0.12, 0.3), bev=0)
        box("Rudders", (s * 0.5, 1.6, 1.4), (0.06, 0.3, 0.6), bev=0.02)


@toy("ToyLighthouse", "Toy Lighthouse", R_, {"Rock": (120, 120, 130), "Red": (225, 40, 45), "White": (250, 250, 250),
     "Rail": (40, 40, 45), "Glass": (220, 240, 255), "Light": (255, 240, 140), "Roof": (225, 40, 45), "Door": (40, 90, 160),
     "Water": (60, 160, 240)}, neon=("Light",), glass=("Glass",))
def b_toylighthouse():
    cyl("Water", (0, 0, 0.06), 1.5, 0.12, segs=20)
    for p, r in (((0, 0, 0.3), 0.9), ((0.6, 0.4, 0.25), 0.5), ((-0.6, 0.3, 0.2), 0.55), ((0.3, -0.6, 0.2), 0.45)):
        blob("Rock", p, (r, r, r * 0.55), subdiv=1)
    for i in range(4):
        z0 = 0.55 + i * 0.6
        r0, r1 = 0.6 - i * 0.07, 0.6 - (i + 1) * 0.07
        cyl("Red" if i % 2 == 0 else "White", (0, 0, z0 + 0.3), r0, 0.6, segs=16, r2=r1)
    box("Door", (0, -0.6, 0.85), (0.3, 0.1, 0.5), bev=0.03)
    cyl("Rail", (0, 0, 2.98), 0.55, 0.08, segs=16)
    torus("Rail", (0, 0, 3.2), 0.52, 0.025, seg=16, ring=3)
    for k in range(8):
        a = math.radians(k * 45)
        rod("Rail", (0.52 * math.cos(a), 0.52 * math.sin(a), 3.0), (0.52 * math.cos(a), 0.52 * math.sin(a), 3.2), 0.02, segs=4)
    cyl("Glass", (0, 0, 3.3), 0.33, 0.55, segs=12)
    sph("Light", (0, 0, 3.3), 0.2)
    cyl("Roof", (0, 0, 3.75), 0.42, 0.35, segs=12, r2=0.05)
    sph("Roof", (0, 0, 3.95), 0.07, subdiv=1)


@toy("VolcanoKit", "Volcano Science Kit", R_, {"Tray": (40, 110, 220), "Rock": (120, 85, 60), "Lava": (255, 90, 20),
     "Lava2": (255, 200, 40), "Grass": (80, 170, 80), "Dino": (90, 200, 120)}, neon=("Lava", "Lava2"), smooth=("Lava2",))
def b_volcanokit():
    box("Tray", (0, 0, 0.08), (3.2, 3.0, 0.16), bev=0.06)
    blob("Grass", (0, 0, 0.16), (1.5, 1.4, 0.08), subdiv=2)
    lathe("Rock", [(1.3, 0.16), (1.15, 0.6), (0.8, 1.3), (0.5, 1.9), (0.45, 1.95), (0.3, 1.85)], segs=14)
    cyl("Lava", (0, 0, 1.88), 0.32, 0.06, segs=12)
    for k, (a, l) in enumerate(((-100, 1.4), (-60, 1.0), (30, 1.2), (160, 0.9))):
        ang = math.radians(a)
        pts = []
        for i in range(6):
            t = i / 5
            r = 0.45 + t * 0.8
            z = 1.95 - t * l * 1.3
            pts.append((r * math.cos(ang + 0.15 * math.sin(t * 6)), r * math.sin(ang + 0.15 * math.sin(t * 6)), z + 0.05 * (1 - t) - (0.12 if t > 0.5 else 0)))
        path("Lava", pts, 0.09, segs=6)
    for p, r in (((0, 0, 2.15), 0.22), ((0.12, 0.05, 2.45), 0.16), ((-0.08, -0.05, 2.7), 0.12), ((0.05, 0, 2.9), 0.08)):
        sph("Lava2", p, r)
    blob("Dino", (1.1, -1.0, 0.45), (0.22, 0.38, 0.22), subdiv=2)
    rod("Dino", (1.1, -1.25, 0.5), (1.1, -1.45, 0.85), 0.09)
    blob("Dino", (1.1, -1.55, 0.9), (0.13, 0.2, 0.12), subdiv=2)
    rod("Dino", (1.1, -0.7, 0.4), (1.1, -0.35, 0.25), 0.08, r2=0.02)
    for sx in (1, -1):
        for sy in (-0.85, -1.15):
            rod("Dino", (1.1 + sx * 0.12, sy, 0.35), (1.1 + sx * 0.12, sy, 0.16), 0.05)


@toy("BumperCar", "Bumper Car", R_, {"Body": (40, 190, 230), "Bumper": (40, 40, 45), "Seat": (225, 40, 45),
     "Wheel": (60, 60, 70), "Pole": (190, 195, 205), "Spark": (255, 240, 120), "Stripe": (255, 205, 40), "Floor": (90, 95, 110)},
     neon=("Spark",))
def b_bumpercar():
    box("Floor", (0, 0, 0.05), (2.6, 3.0, 0.1), bev=0.03)
    torus("Bumper", (0, 0, 0.35), 1.0, 0.22, rot=(0, 0, 0), seg=24, ring=8)
    blob("Body", (0, 0, 0.65), (1.0, 1.25, 0.45), subdiv=3)
    blob("Stripe", (0, -0.2, 0.75), (1.02, 0.22, 0.32), subdiv=2)
    box("Seat", (0, 0.35, 1.1), (0.8, 0.5, 0.5), bev=0.12)
    box("Seat", (0, 0.6, 1.45), (0.8, 0.2, 0.6), bev=0.08)
    rod("Wheel", (0, -0.55, 0.95), (0, -0.35, 1.3), 0.05)
    torus("Wheel", (0, -0.33, 1.33), 0.25, 0.04, rot=(60, 0, 0), seg=14, ring=4)
    rod("Pole", (0, 0.8, 1.0), (0, 0.85, 3.2), 0.05)
    prism("Spark", [(0, 0), (0.2, 0.3), (0.05, 0.3), (0.25, 0.65), (-0.05, 0.25), (0.1, 0.25)], -0.03, 0.03, c=(0, 0.85, 3.1), rot=(0, 0, 90))


@toy("ToyTreehouse", "Toy Treehouse", R_, {"Trunk": (120, 80, 45), "Leaves": (70, 170, 70), "Leaves2": (100, 200, 90),
     "House": (220, 170, 100), "Roof": (210, 60, 50), "Window": (130, 200, 245), "Ladder": (180, 130, 80), "Grass": (90, 180, 80)},
     smooth=("Leaves", "Leaves2"), glass=("Window",))
def b_toytreehouse():
    cyl("Grass", (0, 0, 0.08), 1.5, 0.16, segs=20)
    cyl("Trunk", (0.2, 0.3, 1.2), 0.35, 2.2, segs=10, r2=0.25)
    rod("Trunk", (0.2, 0.3, 1.8), (1.0, 0.6, 2.6), 0.12)
    rod("Trunk", (0.2, 0.3, 2.0), (-0.7, 0.5, 2.8), 0.12)
    for p, r, c in (((0.2, 0.4, 3.2), 0.9, "Leaves"), ((1.0, 0.6, 2.8), 0.6, "Leaves2"), ((-0.7, 0.6, 3.0), 0.6, "Leaves2"),
                    ((0.3, 0.8, 3.8), 0.55, "Leaves2")):
        blob(c, p, (r, r, r * 0.85), subdiv=2)
    box("House", (0.1, -0.1, 1.55), (1.6, 1.2, 0.08), bev=0.02)
    box("House", (0.1, -0.15, 2.0), (1.1, 0.9, 0.8), bev=0.04)
    prism("Roof", [(-0.55, 0), (0.55, 0), (0, 0.55)], -0.65, 0.65, c=(0.1, -0.15, 2.4), rot=(0, 0, 90))
    box("Window", (0.1, -0.61, 2.05), (0.4, 0.04, 0.3), bev=0)
    for s in (1, -1):
        rod("Ladder", (-0.5 + s * 0.2, -0.9, 0.16), (-0.5 + s * 0.2, -0.65, 1.6), 0.04, segs=6)
    for i in range(5):
        z = 0.4 + i * 0.25
        t = (z - 0.16) / 1.44
        bar("Ladder", (-0.7, -0.9 + 0.25 * t, z), (-0.3, -0.9 + 0.25 * t, z), 0.05)


@toy("PenguinSlide", "Penguin Race Slide", R_, {"Tower": (90, 170, 240), "Slide": (255, 205, 40), "Steps": (250, 250, 250),
     "PBody": (40, 40, 50), "PBelly": (250, 250, 250), "PBeak": (255, 160, 40), "Base": (220, 240, 255)}, smooth=("PBody",))
def b_penguinslide():
    cyl("Base", (0, 0, 0.08), 1.6, 0.16, segs=20)
    cyl("Tower", (0, 0, 1.4), 0.35, 2.5, segs=12)
    cyl("Tower", (0, 0, 2.7), 0.6, 0.12, segs=14)
    N = 22
    pts = []
    for i in range(N + 1):
        a = math.radians(-90 + i * 30)
        r = 1.0
        pts.append((r * math.cos(a), r * math.sin(a), 2.65 - i * (2.35 / N)))
    for i in range(N):
        bar("Slide", (pts[i][0], pts[i][1], pts[i][2]), (pts[i + 1][0], pts[i + 1][1], pts[i + 1][2]), 0.42, 0.05)
        ao = math.atan2(pts[i][1], pts[i][0])
        bar("Steps", (pts[i][0] * 1.22, pts[i][1] * 1.22, pts[i][2] + 0.1), (pts[i + 1][0] * 1.22, pts[i + 1][1] * 1.22, pts[i + 1][2] + 0.1), 0.04, 0.12)
    def penguin(p, yaw=0):
        blob("PBody", (p[0], p[1], p[2] + 0.22), (0.17, 0.15, 0.24), subdiv=2)
        blob("PBelly", (p[0], p[1] - 0.08, p[2] + 0.2), (0.12, 0.08, 0.18), subdiv=2)
        cyl("PBeak", (p[0], p[1] - 0.17, p[2] + 0.36), 0.04, 0.1, axis='Y', segs=6, r2=0.0)
    penguin((0.3, -0.2, 2.76))
    penguin((-0.3, 0.1, 2.76))
    penguin((pts[10][0], pts[10][1], pts[10][2] + 0.03))
    penguin((pts[N][0] + 0.2, pts[N][1] - 0.3, 0.16))
