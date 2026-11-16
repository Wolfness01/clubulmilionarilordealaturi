# New Celestial toys (roster 184-191). Front = Blender -Y. Sizes are auto-scaled by build_new_toys.py.
R_ = "Celestial"


@toy("SolarSystemMobile", "Solar System Mobile", R_, {"Stand": (40, 40, 60), "Arms": (255, 205, 60), "Sun": (255, 190, 40),
     "Mercury": (180, 170, 160), "Earth": (60, 140, 240), "Mars": (220, 90, 50), "Jupiter": (230, 170, 110), "Saturn": (240, 210, 140),
     "Neptune": (80, 110, 240), "Rings": (250, 230, 170)}, neon=("Sun",), smooth=("Sun", "Earth", "Jupiter", "Saturn", "Neptune"))
def b_solarsystemmobile():
    cyl("Stand", (0, 0, 0.12), 1.2, 0.24, segs=16)
    rod("Stand", (0, 0, 0.24), (0, 0, 3.4), 0.07)
    sph("Sun", (0, 0, 2.1), 0.5, subdiv=3)
    planets = [("Mercury", 0.75, 0.1, 30), ("Earth", 1.05, 0.17, 110), ("Mars", 1.3, 0.14, 200), ("Jupiter", 1.6, 0.3, 300),
               ("Saturn", 1.6, 0.24, 160), ("Neptune", 1.2, 0.18, 250)]
    for i, (p, R, r, a) in enumerate(planets):
        z = 3.3 - (i % 3) * 0.15
        ang = math.radians(a)
        x, y = R * math.cos(ang), R * math.sin(ang)
        rod("Arms", (0, 0, z), (x, y, z), 0.025, segs=5)
        rod("Arms", (x, y, z), (x, y, 2.2 - (i % 2) * 0.4 + r), 0.012, segs=4)
        pz = 2.2 - (i % 2) * 0.4
        sph(p, (x, y, pz), r, subdiv=2)
        if p == "Saturn":
            torus("Rings", (x, y, pz), 0.38, 0.04, rot=(20, 0, 0), seg=18, ring=3)
    sph("Arms", (0, 0, 3.45), 0.1, subdiv=1)


@toy("CrystalDragon", "Crystal Dragon", R_, {"Crystal": (150, 210, 255), "CrystalDeep": (90, 140, 240), "Eyes": (255, 80, 220),
     "Base": (60, 50, 100), "Gems": (220, 120, 255)}, neon=("Eyes", "Gems"))
def b_crystaldragon():
    cyl("Base", (0, 0, 0.15), 1.4, 0.3, segs=8)
    for k in range(8):
        a = math.radians(k * 45 + 10)
        cyl("Gems", (1.1 * math.cos(a), 1.1 * math.sin(a), 0.45), 0.12, 0.35, segs=5, r2=0.0)
    pts = []
    for i in range(14):
        t = i / 13
        a = t * 2 * math.pi * 1.1
        r = 0.9 - t * 0.5
        pts.append((r * math.cos(a), r * math.sin(a), 0.5 + t * 2.0))
    for i, p in enumerate(pts):
        blob("Crystal" if i % 2 else "CrystalDeep", p, (0.3 - i * 0.012,) * 3, rot=(i * 20, i * 13, 0), subdiv=1)
        if i % 2 == 0 and i < 12:
            cyl("CrystalDeep", (p[0], p[1], p[2] + 0.3), 0.08, 0.3, segs=4, r2=0.0)
    h = pts[-1]
    head = (h[0], h[1] - 0.3, h[2] + 0.35)
    blob("Crystal", head, (0.28, 0.42, 0.26), subdiv=1)
    cyl("CrystalDeep", (head[0], head[1] - 0.45, head[2] - 0.05), 0.15, 0.4, axis='Y', segs=5, r2=0.03)
    for s in (1, -1):
        sph("Eyes", (head[0] + s * 0.16, head[1] - 0.25, head[2] + 0.1), 0.06, subdiv=1)
        rod("CrystalDeep", (head[0] + s * 0.12, head[1] + 0.1, head[2] + 0.2), (head[0] + s * 0.3, head[1] + 0.4, head[2] + 0.65), 0.06, segs=4, r2=0.0)
        prism("Crystal", [(0, 0), (0.5, 0.9), (0.8, 0.6), (1.1, 1.0), (1.0, 0.1)], -0.04, 0.04,
              c=(pts[6][0] + s * 0.2, pts[6][1], pts[6][2]), rot=(0, 0, -s * 50))


@toy("GalaxyJar", "Galaxy Jar", R_, {"Jar": (210, 230, 255), "Space": (40, 25, 80), "Swirl1": (255, 110, 230), "Swirl2": (110, 200, 255),
     "Stars": (255, 250, 200), "Cork": (190, 140, 90), "Twine": (230, 200, 150)}, neon=("Swirl1", "Swirl2", "Stars"), glass=("Jar",))
def b_galaxyjar():
    lathe("Jar", [(0.9, 0.0), (1.0, 0.15), (1.05, 1.8), (0.85, 2.3), (0.55, 2.55), (0.5, 2.75)], segs=20)
    blob("Space", (0, 0, 1.2), (0.92, 0.92, 1.0), subdiv=2)
    for k, c in enumerate(("Swirl1", "Swirl2")):
        for i in range(16):
            t = i / 15
            a = t * 3 * math.pi + k * math.pi
            r = 0.15 + t * 0.85
            sph(c, (r * math.cos(a), r * math.sin(a) - 0.05, 1.2 + (t - 0.5) * 0.4 * (1 if k else -1)), 0.13 - t * 0.06, subdiv=1)
    import random as _r
    _r.seed(11)
    for i in range(18):
        a = _r.uniform(0, 2 * math.pi)
        r = _r.uniform(0.2, 0.95)
        sph("Stars", (r * math.cos(a), r * math.sin(a), _r.uniform(0.4, 2.0)), 0.04 + 0.03 * (i % 3 == 0), subdiv=1)
    cyl("Cork", (0, 0, 2.95), 0.5, 0.45, segs=14, r2=0.56)
    torus("Twine", (0, 0, 2.6), 0.56, 0.04, seg=16, ring=3)
    star("Stars", (0, -1.08, 1.4), 0.2, 0.08, 0.04)


@toy("CometRacer", "Comet Racer", R_, {"Body": (60, 40, 140), "Stripe": (90, 220, 255), "Glass": (180, 230, 255),
     "Wheels": (30, 30, 40), "Rims": (90, 220, 255), "Comet": (255, 200, 60), "Tail1": (255, 120, 220), "Tail2": (110, 200, 255),
     "Stand": (40, 40, 60)}, neon=("Stripe", "Rims", "Comet", "Tail1", "Tail2"), glass=("Glass",))
def b_cometracer():
    cyl("Stand", (0, 0.4, 0.1), 1.2, 0.2, segs=16)
    rod("Stand", (0, 0.2, 0.2), (0, 0.0, 0.7), 0.08)
    blob("Body", (0, -0.2, 1.0), (0.65, 1.4, 0.32), subdiv=2)
    blob("Glass", (0, -0.15, 1.3), (0.38, 0.55, 0.2), subdiv=2)
    blob("Stripe", (0, -0.25, 1.05), (0.66, 1.2, 0.08), subdiv=2)
    for s in (1, -1):
        for y in (-0.9, 0.55):
            cyl("Wheels", (s * 0.62, y, 0.85), 0.26, 0.2, axis='X', segs=14)
            cyl("Rims", (s * 0.73, y, 0.85), 0.14, 0.04, axis='X', segs=10)
        prism("Body", [(0, 0), (0.5, 0.0), (0.6, 0.4), (0.2, 0.3)], -0.03, 0.03, c=(s * 0.3, 0.9, 1.2), rot=(0, s * -15, 0))
    sph("Comet", (0, -1.55, 1.05), 0.2)
    for k, c in enumerate(("Tail1", "Tail2", "Comet")):
        off = (k - 1) * 0.25
        pts = [(off * 0.3, 1.1, 1.05), (off, 1.7, 1.3 + off * 0.3), (off * 1.6, 2.3, 1.7 + off * 0.5)]
        for i in range(2):
            rod(c, pts[i], pts[i + 1], 0.18 - i * 0.06, segs=8, r2=0.12 - i * 0.06)
    for p in ((0.5, 2.5, 2.0), (-0.6, 2.4, 1.9), (0.1, 2.7, 2.3)):
        star("Comet", p, 0.15, 0.06, 0.04)


@toy("MoonBunnyLamp", "Moon Bunny Lamp", R_, {"Moon": (255, 235, 150), "Craters": (235, 205, 120), "Bunny": (250, 250, 255),
     "Ears": (255, 170, 200), "Eyes": (40, 40, 50), "Base": (60, 70, 140), "Stars": (255, 250, 200), "Cloud": (220, 230, 255)},
     neon=("Moon", "Stars"), smooth=("Moon", "Bunny", "Cloud"))
def b_moonbunnylamp():
    cyl("Base", (0, 0, 0.15), 1.2, 0.3, segs=20)
    for p, r in (((0, 0, 0.45), (0.9, 0.7, 0.25)), ((0.6, -0.1, 0.5), (0.45, 0.4, 0.22)), ((-0.6, 0.1, 0.5), (0.5, 0.4, 0.22))):
        blob("Cloud", p, r, subdiv=2)
    pts = arc((0, 0, 1.95), 1.25, -60, 200, 22)
    for i, p in enumerate(pts):
        t = i / 22
        r = 0.08 + 0.42 * math.sin(t * math.pi)
        sph("Moon", (p[0] * (1 - 0.2 * math.sin(t * math.pi)), p[1], 1.95 + (p[2] - 1.95)), r, subdiv=2)
    for p in ((0.95, -0.35, 1.5), (-0.95, -0.35, 2.4), (-0.4, -0.45, 2.95)):
        sph("Craters", p, 0.12, subdiv=1)
    # bunny sitting in the moon's lap
    b = (0.15, -0.1, 1.15)
    blob("Bunny", b, (0.35, 0.3, 0.35), subdiv=2)
    sph("Bunny", (b[0], b[1] - 0.05, b[2] + 0.45), 0.25)
    for s in (1, -1):
        blob("Bunny", (b[0] + s * 0.1, b[1], b[2] + 0.85), (0.07, 0.05, 0.25), rot=(0, s * 12, 0), subdiv=2)
        blob("Ears", (b[0] + s * 0.1, b[1] - 0.04, b[2] + 0.85), (0.04, 0.03, 0.18), rot=(0, s * 12, 0), subdiv=1)
        sph("Eyes", (b[0] + s * 0.09, b[1] - 0.27, b[2] + 0.5), 0.04, subdiv=1)
    for p in ((-1.0, -0.2, 3.1), (1.1, 0.0, 3.0), (0.0, 0.2, 3.5)):
        star("Stars", p, 0.18, 0.07, 0.05)


@toy("StarWand", "Star Scepter", R_, {"Staff": (240, 240, 255), "Gold": (255, 205, 60), "Star": (255, 230, 90), "Gem": (255, 80, 200),
     "Rings": (120, 220, 255), "Base": (60, 40, 110), "Sparkles": (255, 250, 220)}, neon=("Star", "Gem", "Rings", "Sparkles"))
def b_starwand():
    cyl("Base", (0, 0, 0.15), 0.9, 0.3, segs=8)
    cyl("Gold", (0, 0, 0.32), 0.7, 0.06, segs=8)
    rod("Staff", (0, 0, 0.3), (0, 0, 2.5), 0.09, segs=10)
    for z in (0.7, 1.4, 2.1):
        cyl("Gold", (0, 0, z), 0.14, 0.1, segs=10)
    sph("Gem", (0, 0, 2.55), 0.15)
    star("Star", (0, 0, 3.15), 0.75, 0.32, 0.25)
    sph("Gem", (0, -0.15, 3.15), 0.14)
    torus("Rings", (0, 0, 3.15), 0.95, 0.04, rot=(70, 0, 30), seg=24, ring=3)
    torus("Rings", (0, 0, 3.15), 1.05, 0.035, rot=(70, 0, -40), seg=24, ring=3)
    for k in range(8):
        a = math.radians(k * 45)
        sph("Sparkles", (1.0 * math.cos(a), 0.5 * math.sin(a), 1.3 + (k % 4) * 0.35), 0.06, subdiv=1)


@toy("BlackHoleSpinner", "Black Hole Spinner", R_, {"Hole": (15, 10, 25), "Disk1": (255, 140, 40), "Disk2": (255, 220, 120),
     "Disk3": (200, 80, 255), "Stand": (45, 40, 70), "Gold": (255, 205, 60), "Debris": (190, 180, 220)},
     neon=("Disk1", "Disk2", "Disk3"))
def b_blackholespinner():
    cyl("Stand", (0, 0, 0.12), 1.1, 0.24, segs=8)
    torus("Gold", (0, 0, 0.25), 0.9, 0.04, seg=16, ring=3)
    rod("Stand", (0, 0, 0.24), (0, 0, 1.2), 0.07)
    c = (0, 0, 2.0)
    sph("Hole", c, 0.55, subdiv=3)
    for R, r, part, rot in ((0.8, 0.12, "Disk2", (75, 0, 0)), (1.1, 0.1, "Disk1", (75, 0, 0)), (1.4, 0.07, "Disk3", (75, 0, 0)),
                            (0.75, 0.05, "Disk2", (0, 0, 0))):
        torus(part, c, R, r, rot=rot, seg=28, ring=5)
    import random as _r
    _r.seed(5)
    for i in range(10):
        a = _r.uniform(0, 2 * math.pi)
        R = _r.uniform(1.0, 1.6)
        p = (R * math.cos(a), R * math.sin(a) * math.cos(math.radians(75)), 2.0 + R * math.sin(a) * math.sin(math.radians(75)))
        blob("Debris", p, (0.07, 0.06, 0.05), subdiv=1)


@toy("ToySatellite", "Toy Satellite", R_, {"Body": (230, 175, 60), "Foil": (250, 210, 90), "Panels": (40, 70, 170),
     "Frame": (200, 205, 215), "Dish": (240, 240, 245), "Lights": (90, 255, 140), "Stand": (40, 40, 55)}, neon=("Lights",))
def b_toysatellite():
    cyl("Stand", (0, 0, 0.1), 0.9, 0.2, segs=16)
    rod("Stand", (0, 0, 0.2), (0, 0, 1.5), 0.07)
    box("Body", (0, 0, 2.0), (0.8, 0.8, 0.9), bev=0.05)
    box("Foil", (0, -0.41, 2.0), (0.6, 0.02, 0.7), bev=0)
    for s in (1, -1):
        rod("Frame", (s * 0.4, 0, 2.0), (s * 0.75, 0, 2.0), 0.04)
        for k in range(2):
            x = s * (1.05 + k * 0.65)
            box("Panels", (x, 0, 2.0), (0.6, 0.04, 0.8), bev=0)
            for z in (1.75, 2.0, 2.25):
                box("Frame", (x, -0.03, z), (0.6, 0.02, 0.02), bev=0)
    rod("Frame", (0, 0, 2.45), (0, -0.2, 2.75), 0.04)
    lathe("Dish", [(0.05, 0), (0.55, 0.25), (0.6, 0.3)], (0, -0.2, 2.75), segs=16)
    rod("Frame", (0, -0.2, 2.78), (0, -0.2, 3.15), 0.025, segs=4)
    sph("Lights", (0.3, -0.42, 2.35), 0.05, subdiv=1)
    rod("Frame", (0.2, 0.2, 2.45), (0.4, 0.4, 3.1), 0.02, segs=4)
    sph("Lights", (0.4, 0.4, 3.12), 0.05, subdiv=1)
