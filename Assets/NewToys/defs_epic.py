# New Epic toys (roster 123-134). Front = Blender -Y. Sizes are auto-scaled by build_new_toys.py.
R_ = "Epic"


@toy("ToyCastle", "Toy Castle", R_, {"Stone": (175, 180, 195), "Roofs": (60, 90, 210), "Gate": (130, 85, 50),
     "Flags": (225, 40, 45), "Base": (80, 170, 80), "Windows": (40, 40, 50)})
def b_toycastle():
    box("Base", (0, 0, 0.08), (3.2, 3.2, 0.16), bev=0.05)
    for sx in (1, -1):
        for sy in (1, -1):
            c = (sx * 1.15, sy * 1.15)
            cyl("Stone", (c[0], c[1], 1.1), 0.45, 1.9, segs=12)
            cyl("Roofs", (c[0], c[1], 2.45), 0.55, 0.8, segs=12, r2=0.02)
            cyl("Stone", (c[0], c[1], 2.0), 0.52, 0.12, segs=12)
            rod("Gate", (c[0], c[1], 2.8), (c[0], c[1], 3.25), 0.025, segs=5)
            prism("Flags", [(0, 3.05), (0, 3.25), (0.35, 3.15)], -0.015, 0.015, c=(c[0], c[1], 0), rot=(0, 0, 0))
            box("Windows", (c[0], c[1] - 0.44 * (1 if sy < 0 else -1), 1.4), (0.14, 0.04, 0.3), bev=0)
    for s in (1, -1):
        box("Stone", (0, s * 1.15, 0.85), (2.0, 0.4, 1.4), bev=0.03)
        box("Stone", (s * 1.15, 0, 0.85), (0.4, 2.0, 1.4), bev=0.03)
        for k in range(4):
            box("Stone", (-0.6 + k * 0.4, s * 1.15, 1.67), (0.22, 0.42, 0.25), bev=0.02)
            box("Stone", (s * 1.15, -0.6 + k * 0.4, 1.67), (0.42, 0.22, 0.25), bev=0.02)
    box("Gate", (0, -1.36, 0.6), (0.7, 0.06, 0.9), bev=0.03)
    cyl("Gate", (0, -1.36, 1.05), 0.35, 0.06, axis='Y', segs=12)
    box("Stone", (0, 0, 1.3), (1.0, 1.0, 2.3), bev=0.05)
    cyl("Roofs", (0, 0, 2.75), 0.75, 0.6, segs=4, r2=0.02, rot=(0, 0, 45))


@toy("ChemistrySet", "Chemistry Set", R_, {"Rack": (205, 160, 100), "Glass": (210, 235, 250), "Green": (90, 255, 100),
     "Pink": (255, 80, 200), "Blue": (60, 170, 255), "Orange": (255, 150, 30), "Goggles": (40, 40, 45), "Lens": (120, 200, 240)},
     neon=("Green", "Pink", "Blue", "Orange"), glass=("Glass",))
def b_chemistryset():
    box("Rack", (0, 0, 0.08), (3.0, 1.6, 0.16), bev=0.05)
    box("Rack", (-0.6, 0.3, 0.9), (1.6, 0.5, 0.1), bev=0.02)
    for s in (1, -1):
        box("Rack", (-0.6 + s * 0.75, 0.3, 0.5), (0.1, 0.5, 0.9), bev=0.02)
    for i, c in enumerate(["Green", "Pink", "Blue", "Orange"]):
        x = -1.1 + i * 0.33
        cyl("Glass", (x, 0.3, 1.0), 0.12, 1.1, segs=10)
        cyl(c, (x, 0.3, 0.75 + i * 0.05), 0.1, 0.45 + i * 0.1, segs=10)
    lathe("Glass", [(0.55, 0.16), (0.6, 0.3), (0.2, 1.2), (0.16, 1.6), (0.2, 1.65)], (0.85, 0.1, 0))
    lathe("Green", [(0.5, 0.18), (0.55, 0.3), (0.35, 0.75), (0.01, 0.76)], (0.85, 0.1, 0))
    for p in ((0.85, 0.1, 1.85), (0.95, 0.05, 2.1), (0.8, 0.15, 2.35)):
        sph("Green", p, 0.1, subdiv=1)
    for s in (1, -1):
        cyl("Lens", (0.1 + s * 0.25, -0.5, 0.25), 0.2, 0.1, axis='Y', segs=12, rot=(-60, 0, 0))
        torus("Goggles", (0.1 + s * 0.25, -0.5, 0.25), 0.2, 0.04, rot=(30, 0, 0), seg=12, ring=4)


@toy("BowlingSet", "Mini Bowling Set", R_, {"Pins": (250, 250, 250), "Stripes": (225, 40, 45), "Ball": (60, 60, 200),
     "Holes": (25, 25, 30), "Lane": (205, 160, 100)}, smooth=("Pins", "Ball"))
def b_bowlingset():
    box("Lane", (0, 0.2, 0.05), (2.6, 3.0, 0.1), bev=0.03)
    prof = [(0.15, 0.1), (0.24, 0.3), (0.27, 0.55), (0.14, 0.95), (0.12, 1.05), (0.18, 1.25), (0.14, 1.42), (0.01, 1.48)]
    rows = [[0], [-0.33, 0.33], [-0.66, 0, 0.66]]
    for r, xs in enumerate(rows):
        for x in xs:
            p = (x, 0.3 + r * 0.55, 0)
            lathe("Pins", prof, p, segs=12)
            cyl("Stripes", (p[0], p[1], 1.0), 0.135, 0.06, segs=12)
            cyl("Stripes", (p[0], p[1], 1.1), 0.14, 0.05, segs=12)
    sph("Ball", (0.4, -0.95, 0.5), 0.42, subdiv=3)
    for dx, dz in ((-0.08, 0.68), (0.08, 0.68), (0, 0.55)):
        sph("Holes", (0.4 + dx, -1.33, dz), 0.06, subdiv=1)


@toy("IceCreamCart", "Ice Cream Cart", R_, {"Cart": (250, 250, 250), "Trim": (90, 190, 240), "Umbrella": (250, 110, 180),
     "UStripe": (250, 250, 250), "Pole": (190, 195, 205), "Wheels": (40, 40, 45), "Cone": (220, 165, 90),
     "Pink": (255, 150, 200), "Mint": (150, 240, 190), "Choc": (120, 70, 40)}, smooth=("Pink", "Mint", "Choc"))
def b_icecreamcart():
    box("Cart", (0, 0, 0.95), (2.2, 1.2, 1.0), bev=0.12)
    box("Trim", (0, 0, 0.5), (2.25, 1.25, 0.12), bev=0.03)
    box("Trim", (0, 0, 1.47), (2.3, 1.3, 0.1), bev=0.03)
    for s in (1, -1):
        cyl("Wheels", (s * 0.75, -0.62, 0.3), 0.3, 0.12, axis='Y', segs=14)
        cyl("Wheels", (s * 0.75, 0.62, 0.3), 0.3, 0.12, axis='Y', segs=14)
    rod("Pole", (1.1, 0, 1.0), (1.6, 0, 1.3), 0.05)
    cyl("Pole", (-0.6, 0.2, 2.3), 0.05, 1.7, segs=8)
    for k in range(8):
        cyl("Umbrella" if k % 2 == 0 else "UStripe", (-0.6, 0.2, 3.3), 1.2, 0.5, segs=3, r2=0.02,
            rot=(0, 0, k * 45))
    for x, c in ((0.0, "Pink"), (0.45, "Mint"), (0.9, "Choc")):
        cyl("Cone", (x, -0.1, 1.72), 0.03, 0.4, segs=10, r2=0.16)
        sph(c, (x, -0.1, 2.0), 0.2)


@toy("ToyDrone", "Toy Drone", R_, {"Body": (250, 250, 250), "Arms": (50, 50, 60), "Guards": (255, 140, 30),
     "Props": (40, 40, 45), "Camera": (30, 30, 35), "Lens": (90, 180, 255), "LED": (60, 255, 120), "Legs": (50, 50, 60)},
     neon=("LED",))
def b_toydrone():
    blob("Body", (0, 0, 1.0), (0.6, 0.85, 0.32), subdiv=2)
    for sx in (1, -1):
        for sy in (1, -1):
            e = (sx * 1.15, sy * 1.15, 1.05)
            rod("Arms", (sx * 0.3, sy * 0.4, 1.0), e, 0.07)
            cyl("Arms", (e[0], e[1], 1.15), 0.12, 0.25, segs=10)
            torus("Guards", (e[0], e[1], 1.3), 0.6, 0.05, seg=20, ring=4)
            box("Props", (e[0], e[1], 1.32), (1.0, 0.12, 0.03), (0, 0, 30 * sx * sy), bev=0)
            sph("LED", (e[0], e[1], 0.92), 0.07, subdiv=1)
    for s in (1, -1):
        bar("Legs", (s * 0.35, 0, 0.75), (s * 0.5, 0, 0.1), 0.07)
        bar("Legs", (s * 0.5, -0.5, 0.08), (s * 0.5, 0.5, 0.08), 0.08)
    sph("Camera", (0, -0.75, 0.82), 0.18)
    cyl("Lens", (0, -0.9, 0.82), 0.09, 0.06, axis='Y', segs=10)


@toy("LaserTagSet", "Laser Tag Set", R_, {"Body": (40, 45, 60), "Shell": (60, 200, 255), "Light": (60, 255, 255),
     "Red": (255, 50, 70), "Target": (250, 250, 250), "Stand": (60, 60, 70)}, neon=("Light", "Red"))
def b_lasertagset():
    box("Stand", (0, 0, 0.08), (3.0, 1.8, 0.16), bev=0.05)
    # blaster on a peg
    rod("Stand", (-0.6, 0, 0.16), (-0.6, 0, 0.9), 0.08)
    box("Body", (-0.6, -0.2, 1.2), (0.45, 1.6, 0.45), bev=0.12)
    box("Shell", (-0.6, -0.2, 1.47), (0.5, 1.4, 0.12), bev=0.04)
    cyl("Shell", (-0.6, -1.05, 1.22), 0.2, 0.3, axis='Y', segs=12)
    cyl("Light", (-0.6, -1.22, 1.22), 0.13, 0.06, axis='Y', segs=12)
    box("Body", (-0.6, 0.3, 0.85), (0.3, 0.3, 0.6), (-20, 0, 0), bev=0.06)
    box("Light", (-0.6, -0.2, 1.55), (0.12, 1.0, 0.05), bev=0)
    box("Shell", (-0.6, 0.55, 1.25), (0.4, 0.3, 0.35), bev=0.06)
    # target disc
    rod("Stand", (0.8, 0.3, 0.16), (0.8, 0.3, 1.1), 0.06)
    cyl("Target", (0.8, 0.3, 1.6), 0.6, 0.12, axis='Y', segs=20)
    cyl("Body", (0.8, 0.23, 1.6), 0.45, 0.04, axis='Y', segs=20)
    cyl("Red", (0.8, 0.2, 1.6), 0.28, 0.04, axis='Y', segs=16)
    cyl("Light", (0.8, 0.17, 1.6), 0.1, 0.04, axis='Y', segs=12)


@toy("ToyKitchen", "Toy Kitchen", R_, {"Cabinet": (250, 250, 250), "Top": (90, 190, 240), "Burners": (40, 40, 45),
     "Oven": (60, 60, 70), "Window": (150, 200, 230), "Knobs": (255, 80, 120), "Faucet": (190, 195, 205),
     "Pot": (225, 40, 45), "Back": (255, 205, 60)}, glass=("Window",))
def b_toykitchen():
    box("Cabinet", (0, 0, 0.9), (2.8, 1.2, 1.8), bev=0.05)
    box("Top", (0, 0, 1.85), (2.9, 1.3, 0.1), bev=0.03)
    box("Back", (0, 0.6, 2.4), (2.9, 0.12, 1.0), bev=0.04)
    for k in range(4):
        x = -1.1 + (k % 2) * 0.6
        y = -0.25 + (k // 2) * 0.45
        cyl("Burners", (x, y, 1.92), 0.2, 0.04, segs=14)
    box("Oven", (-0.8, -0.61, 0.85), (1.0, 0.04, 1.0), bev=0.03)
    box("Window", (-0.8, -0.64, 0.9), (0.7, 0.03, 0.55), bev=0)
    box("Faucet", (-0.8, -0.65, 1.28), (0.6, 0.06, 0.06), bev=0)
    for i in range(4):
        cyl("Knobs", (-1.25 + i * 0.3, -0.62, 1.6), 0.08, 0.08, axis='Y', segs=10)
    cyl("Window", (0.75, -0.05, 1.86), 0.42, 0.08, segs=16)
    box("Cabinet", (0.75, -0.61, 0.8), (1.0, 0.04, 1.2), bev=0.02)
    cyl("Knobs", (0.75, -0.65, 1.1), 0.06, 0.06, axis='Y', segs=8)
    path("Faucet", [(0.75, 0.45, 1.9), (0.75, 0.45, 2.4), (0.75, 0.1, 2.45), (0.75, 0.05, 2.25)], 0.06)
    lathe("Pot", [(0.3, 1.94), (0.32, 2.3), (0.33, 2.32)], (-1.1, -0.25, 0))
    rod("Burners", (-1.4, -0.25, 2.25), (-1.75, -0.25, 2.28), 0.04)


@toy("PandaPlush", "Panda Plush", R_, {"White": (250, 250, 250), "Black": (40, 40, 45), "Eyes": (250, 250, 250),
     "Bamboo": (110, 200, 80), "Nose": (40, 40, 45)}, smooth=("White", "Black"))
def b_pandaplush():
    blob("White", (0, 0.1, 0.85), (0.85, 0.75, 0.85), subdiv=3)
    blob("White", (0, -0.05, 1.95), (0.68, 0.62, 0.58), subdiv=3)
    for s in (1, -1):
        sph("Black", (s * 0.5, 0, 2.45), 0.22)
        blob("Black", (s * 0.25, -0.55, 2.0), (0.17, 0.08, 0.22), rot=(0, s * 25, 0), subdiv=2)
        sph("Eyes", (s * 0.25, -0.62, 2.05), 0.06, subdiv=1)
        blob("Black", (s * 0.4, -0.55, 0.25), (0.25, 0.35, 0.22), subdiv=2)
        blob("Black", (s * 0.65, -0.35, 1.15), (0.22, 0.4, 0.22), rot=(-35, 0, 0), subdiv=2)
    blob("Black", (0, 0.15, 1.35), (0.85, 0.7, 0.18), subdiv=2)
    blob("White", (0, -0.6, 1.8), (0.22, 0.12, 0.15), subdiv=2)
    sph("Nose", (0, -0.7, 1.86), 0.07, subdiv=1)
    rod("Bamboo", (-0.9, -0.75, 0.4), (0.4, -0.75, 2.4), 0.08, segs=8)
    for t in (0.3, 0.6):
        p = (-0.9 + 1.3 * t, -0.75, 0.4 + 2.0 * t)
        sph("Bamboo", p, 0.1, subdiv=1)
    prism("Bamboo", [(0, 0), (0.4, 0.15), (0.05, 0.12)], -0.01, 0.01, c=(0.4, -0.75, 2.4), rot=(0, 0, 90))


@toy("ToyMicroscope", "Toy Microscope", R_, {"Body": (250, 250, 250), "Arm": (40, 120, 220), "Metal": (190, 195, 205),
     "Lens": (60, 60, 70), "Stage": (40, 40, 45), "Slide": (150, 230, 255), "Knob": (255, 205, 40)})
def b_toymicroscope():
    box("Body", (0, 0.1, 0.12), (1.6, 1.8, 0.24), bev=0.08)
    box("Arm", (0, 0.65, 1.0), (0.4, 0.4, 1.6), (12, 0, 0), bev=0.1)
    blob("Arm", (0, 0.45, 1.95), (0.3, 0.45, 0.25), subdiv=2)
    box("Stage", (0, -0.05, 0.95), (1.0, 0.9, 0.08), bev=0.02)
    box("Slide", (0, -0.15, 1.01), (0.7, 0.3, 0.03), bev=0)
    rod("Body", (0, 0.1, 2.55), (0, -0.3, 1.35), 0.18, segs=14)
    rod("Lens", (0, 0.2, 2.8), (0, 0.1, 2.55), 0.12, segs=12)
    cyl("Lens", (0, 0.22, 2.88), 0.15, 0.08, segs=12)
    for a in (-30, 0, 30):
        rod("Metal", (0, -0.25, 1.4), (math.sin(math.radians(a)) * 0.2, -0.35, 1.15), 0.06, segs=8)
    for s in (1, -1):
        cyl("Knob", (s * 0.3, 0.7, 1.1), 0.18, 0.1, axis='X', segs=12)
    box("Metal", (0, -0.05, 0.6), (0.3, 0.3, 0.6), bev=0.03)


@toy("DartBoard", "Magnetic Dart Board", R_, {"Board": (40, 40, 45), "Ring1": (225, 40, 45), "Ring2": (250, 245, 225),
     "Ring3": (40, 160, 80), "Bull": (255, 205, 40), "Stand": (205, 160, 100), "Darts": (40, 110, 230), "Flights": (255, 140, 30)})
def b_dartboard():
    box("Stand", (0, 0.4, 0.08), (2.0, 1.4, 0.16), bev=0.05)
    for s in (1, -1):
        bar("Stand", (s * 0.6, 0.6, 0.15), (s * 0.4, 0.15, 2.0), 0.14)
    c = (0, 0, 1.9)
    cyl("Board", c, 1.25, 0.2, axis='Y', segs=24)
    for r, part, dy in ((1.05, "Ring1", -0.11), (0.85, "Ring2", -0.12), (0.65, "Ring3", -0.13), (0.45, "Ring2", -0.14),
                        (0.25, "Ring1", -0.15), (0.1, "Bull", -0.16)):
        cyl(part, (0, dy, 1.9), r, 0.02, axis='Y', segs=24)
    for dx, dz in ((0.3, 0.2), (-0.5, -0.3), (0.05, -0.05)):
        rod("Darts", (dx, -0.15, 1.9 + dz), (dx, -0.75, 1.9 + dz), 0.04)
        for s in (1, -1):
            box("Flights", (dx, -0.7, 1.9 + dz), (0.03 if s > 0 else 0.22, 0.2, 0.22 if s > 0 else 0.03), bev=0)


@toy("RCSpeedboat", "RC Speedboat", R_, {"Hull": (225, 40, 45), "Deck": (250, 250, 250), "Stripe": (255, 205, 40),
     "Glass": (150, 210, 245), "Motor": (40, 40, 45), "Stand": (60, 60, 70), "Water": (60, 160, 240)}, glass=("Glass",))
def b_rcspeedboat():
    cyl("Water", (0, 0, 0.06), 1.5, 0.12, segs=20)
    for s in (1, -1):
        box("Stand", (0, s * 0.7, 0.4), (0.2, 0.15, 0.6), bev=0)
    prism("Hull", [(-1.7, 0.95), (-1.0, 0.65), (1.4, 0.65), (1.55, 1.05), (1.55, 1.25), (-1.7, 1.25)], -0.5, 0.5, rot=(0, 0, 0))
    for s in (1, -1):
        prism("Hull", [(-1.7, 0.95), (-1.0, 0.65), (-0.6, 0.65), (-1.8, 1.25)], 0, 0.01, c=(s * 0.5, 0, 0))
    box("Deck", (0, 0.1, 1.28), (0.95, 2.6, 0.08), (0, 0, 90) if False else (0, 0, 0), bev=0.02)
    prism("Stripe", [(-1.5, 1.05), (1.5, 1.05), (1.5, 1.15), (-1.5, 1.15)], -0.51, 0.51)
    prism("Glass", [(-0.4, 1.3), (0.0, 1.3), (0.1, 1.65), (-0.1, 1.65)], -0.4, 0.4)
    box("Deck", (0, 0.45, 1.45), (0.6, 0.6, 0.25), bev=0.08)
    box("Motor", (0, 1.65, 1.15), (0.4, 0.3, 0.6), bev=0.08)
    cyl("Motor", (0, 1.7, 0.75), 0.06, 0.4, segs=8)


@toy("FishingGame", "Magnetic Fishing Game", R_, {"Pond": (40, 130, 230), "Rim": (255, 205, 40), "Water": (90, 200, 255),
     "Fish1": (255, 120, 40), "Fish2": (250, 90, 170), "Fish3": (90, 210, 90), "Mouth": (40, 40, 45), "Rods": (225, 40, 45),
     "Line": (250, 250, 250)})
def b_fishinggame():
    cyl("Pond", (0, 0, 0.35), 1.3, 0.7, segs=24)
    torus("Rim", (0, 0, 0.72), 1.3, 0.08, seg=24, ring=5)
    cyl("Water", (0, 0, 0.7), 1.25, 0.04, segs=24)
    cols = ["Fish1", "Fish2", "Fish3"]
    for k in range(7):
        a = math.radians(k * 360 / 7)
        r = 0.85 if k < 6 else 0
        p = (r * math.cos(a), r * math.sin(a), 0.95)
        c = cols[k % 3]
        blob(c, p, (0.18, 0.18, 0.28), subdiv=2)
        cyl("Mouth", (p[0], p[1], 1.22), 0.1, 0.03, segs=10)
        torus(c, (p[0], p[1], 1.22), 0.11, 0.03, seg=10, ring=4)
    for s in (1, -1):
        rod("Rods", (s * 1.5, -0.6, 0.05), (s * 0.6, -0.4, 2.0), 0.04)
        rod("Line", (s * 0.6, -0.4, 2.0), (s * 0.55, -0.35, 1.4), 0.015, segs=5)
        sph("Rim", (s * 0.55, -0.35, 1.38), 0.07, subdiv=1)
