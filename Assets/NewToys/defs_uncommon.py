# New Uncommon toys (roster 97-109). Front = Blender -Y. Sizes are auto-scaled by build_new_toys.py.
R_ = "Uncommon"


@toy("SpinningTop", "Spinning Top", R_, {"Tip": (90, 90, 100), "Red": (220, 40, 45), "Band": (255, 205, 40),
     "Blue": (40, 100, 220), "Handle": (205, 160, 100), "Dots": (250, 250, 250)}, smooth=("Red", "Blue"))
def b_spinningtop():
    cyl("Tip", (0, 0, 0.12), 0.03, 0.24, r2=0.12, segs=10)
    cyl("Red", (0, 0, 0.6), 0.12, 0.72, r2=1.0, segs=20)
    cyl("Band", (0, 0, 1.04), 1.04, 0.16, segs=24)
    cyl("Blue", (0, 0, 1.33), 1.0, 0.42, r2=0.55, segs=20)
    cyl("Red", (0, 0, 1.6), 0.55, 0.12, r2=0.38, segs=20)
    cyl("Handle", (0, 0, 1.95), 0.08, 0.6, segs=10)
    sph("Band", (0, 0, 2.3), 0.15)
    for k in range(8):
        a = math.radians(k * 45)
        sph("Dots", (1.05 * math.cos(a), 1.05 * math.sin(a), 1.04), 0.09, subdiv=1)
        sph("Dots", (0.8 * math.cos(a + 0.4), 0.8 * math.sin(a + 0.4), 1.3), 0.08, subdiv=1)


@toy("CandyCaneWhistle", "Candy-Cane Whistle", R_, {"Red": (215, 30, 40), "White": (250, 250, 250),
     "Whistle": (255, 200, 40), "Slot": (40, 40, 45), "Stand": (40, 140, 70)})
def b_candycanewhistle():
    cyl("Stand", (0, 0, 0.08), 0.6, 0.16, segs=18)
    n = 10
    for i in range(n):
        cyl("Red" if i % 2 == 0 else "White", (0, 0, 0.16 + 0.11 + i * 0.2), 0.16, 0.2, segs=12)
    pts = arc((0.45, 0, 2.16), 0.45, 180, 0, 10)
    for i, p in enumerate(pts):
        sph("Red" if i % 2 == 0 else "White", p, 0.17)
    for i in range(3):
        cyl("Red" if i % 2 == 0 else "White", (0.9, 0, 2.06 - i * 0.18), 0.16, 0.18, segs=12)
    box("Whistle", (0, 0, 1.1), (0.55, 0.55, 0.7), bev=0.1)
    box("Slot", (0, -0.28, 1.25), (0.3, 0.04, 0.12), bev=0)
    cyl("Whistle", (0.9, 0, 1.6), 0.13, 0.4, segs=12)


@toy("ABCBlocks", "ABC Wooden Blocks", R_, {"BlockRed": (225, 60, 55), "BlockBlue": (60, 120, 220),
     "BlockGreen": (80, 185, 90), "Letters": (255, 245, 225), "Edge": (205, 160, 100)})
def b_abcblocks():
    S = 1.1
    blocks = [("BlockRed", (-0.6, 0, S / 2), 0), ("BlockBlue", (0.6, 0.05, S / 2), 0), ("BlockGreen", (0.0, 0.0, S * 1.5 + 0.02), 0)]
    for part, c, _ in blocks:
        box(part, c, (S, S, S), bev=0.1)
        for dz in (S / 2 - 0.04, -S / 2 + 0.04):
            box("Edge", (c[0], c[1], c[2] + dz), (S + 0.03, S + 0.03, 0.08), bev=0.02)
    f = -S / 2 - 0.04
    def L(c, pts):
        for a, b in pts:
            bar("Letters", (c[0] + a[0], c[1] + f, c[2] + a[1]), (c[0] + b[0], c[1] + f, c[2] + b[1]), 0.1)
    # A
    L(blocks[0][1], [((-0.25, -0.3), (0, 0.3)), ((0, 0.3), (0.25, -0.3)), ((-0.13, -0.02), (0.13, -0.02))])
    # B
    L(blocks[1][1], [((-0.2, -0.32), (-0.2, 0.32)), ((-0.2, 0.3), (0.12, 0.3)), ((-0.2, 0), (0.15, 0)),
                     ((-0.2, -0.3), (0.15, -0.3)), ((0.15, 0.3), (0.2, 0.05)), ((0.18, 0), (0.2, -0.3))])
    # C
    L(blocks[2][1], [((-0.22, -0.3), (-0.22, 0.3)), ((-0.22, 0.3), (0.22, 0.3)), ((-0.22, -0.3), (0.22, -0.3))])


@toy("MarbleBag", "Marble Bag", R_, {"Bag": (120, 70, 160), "Tie": (255, 205, 40), "Red": (230, 50, 60),
     "Blue": (50, 140, 240), "Green": (70, 200, 110), "Orange": (255, 150, 40)}, smooth=("Bag",))
def b_marblebag():
    blob("Bag", (0, 0.2, 0.8), (0.85, 0.8, 0.85), subdiv=3)
    cyl("Bag", (0, 0.2, 1.65), 0.3, 0.3, segs=14)
    torus("Tie", (0, 0.2, 1.68), 0.32, 0.07, seg=14, ring=5)
    cyl("Bag", (0, 0.2, 1.95), 0.3, 0.35, r2=0.55, segs=14)
    bar("Tie", (0.3, -0.05, 1.68), (0.55, -0.3, 1.2), 0.07)
    bar("Tie", (0.32, -0.02, 1.68), (0.7, -0.15, 1.3), 0.07)
    cols = ["Red", "Blue", "Green", "Orange"]
    pos = [(-0.6, -0.75, 0.2), (-0.1, -0.85, 0.2), (0.4, -0.8, 0.2), (0.85, -0.45, 0.2), (-0.3, -1.15, 0.2), (0.2, -1.2, 0.2)]
    for i, p in enumerate(pos):
        sph(cols[i % 4], p, 0.2)


@toy("ToyTrumpet", "Toy Trumpet", R_, {"Body": (255, 200, 40), "Valves": (220, 40, 45), "Stand": (40, 110, 220),
     "Mouth": (245, 245, 245)})
def b_toytrumpet():
    box("Stand", (0, 0, 0.08), (2.4, 0.8, 0.16), bev=0.05)
    for x in (-0.6, 0.6):
        box("Stand", (x, 0, 0.35), (0.12, 0.12, 0.4), bev=0)
    z = 0.75
    rod("Body", (-1.2, 0, z), (0.7, 0, z), 0.12, segs=12)
    cyl("Body", (1.05, 0, z), 0.13, 0.7, axis='X', segs=16, r2=0.6)
    rod("Body", (-1.0, 0, z + 0.45), (0.5, 0, z + 0.45), 0.1, segs=10)
    torus("Body", (0.5, 0, z + 0.225), 0.225, 0.1, rot=(90, 0, 0), seg=10, ring=5)
    torus("Body", (-1.0, 0, z + 0.225), 0.225, 0.1, rot=(90, 0, 0), seg=10, ring=5)
    for i in range(3):
        x = -0.4 + i * 0.3
        cyl("Body", (x, 0, z + 0.25), 0.1, 0.65, segs=10)
        cyl("Valves", (x, 0, z + 0.65), 0.13, 0.14, segs=12)
    cyl("Mouth", (-1.32, 0, z), 0.06, 0.25, axis='X', segs=10, r2=0.14)


@toy("BabyRattle", "Baby Rattle", R_, {"Handle": (90, 190, 240), "Ball": (255, 150, 190), "Ring": (255, 220, 60),
     "Beads": (140, 220, 120)}, smooth=("Ball",))
def b_babyrattle():
    sph("Ring", (0, 0, 0.2), 0.32)
    cyl("Handle", (0, 0, 0.85), 0.16, 1.1, segs=12)
    torus("Ring", (0, 0, 0.75), 0.2, 0.06, seg=12, ring=4)
    torus("Ring", (0, 0, 1.15), 0.2, 0.06, seg=12, ring=4)
    sph("Ball", (0, 0, 2.0), 0.72, subdiv=3)
    torus("Ring", (0, 0, 2.0), 0.74, 0.07, seg=20, ring=5)
    torus("Ring", (0, 0, 2.0), 0.74, 0.07, rot=(90, 0, 0), seg=20, ring=5)
    for k in range(6):
        a = math.radians(30 + k * 60)
        sph("Beads", (0.6 * math.cos(a), 0.6 * math.sin(a), 2.3), 0.12, subdiv=1)


@toy("SqueakyHammer", "Squeaky Hammer", R_, {"Head": (220, 40, 45), "Caps": (255, 205, 40), "Handle": (50, 110, 220),
     "Grip": (255, 205, 40)})
def b_squeakyhammer():
    cyl("Head", (0, 0, 0.55), 0.55, 1.6, axis='X', segs=18)
    for s in (1, -1):
        cyl("Caps", (s * 0.85, 0, 0.55), 0.6, 0.12, axis='X', segs=18)
        cyl("Caps", (s * 0.95, 0, 0.55), 0.45, 0.1, axis='X', segs=18)
    cyl("Handle", (0, 0, 1.75), 0.17, 1.6, segs=12)
    for i in range(3):
        torus("Grip", (0, 0, 1.6 + i * 0.35), 0.18, 0.05, seg=12, ring=4)
    sph("Grip", (0, 0, 2.6), 0.22)


@toy("StickyHand", "Stretchy Sticky Hand", R_, {"Hand": (90, 230, 90), "String": (70, 200, 80), "Base": (250, 120, 200)},
     smooth=("Hand",))
def b_stickyhand():
    cyl("Base", (0, 0, 0.1), 0.6, 0.2, segs=16)
    pts = []
    for i in range(36):
        a = i * 0.55
        pts.append((0.35 * math.cos(a), 0.35 * math.sin(a), 0.25 + i * 0.035))
    path("String", pts, 0.04, segs=6)
    rod("String", pts[-1], (0, 0, 1.55), 0.05)
    blob("Hand", (0, 0, 1.9), (0.5, 0.15, 0.45), subdiv=2)
    for i, (x, l) in enumerate([(-0.36, 0.42), (-0.15, 0.55), (0.06, 0.6), (0.26, 0.5)]):
        rod("Hand", (x, 0, 2.2), (x * 1.2, 0, 2.2 + l), 0.09, segs=8)
        sph("Hand", (x * 1.2, 0, 2.2 + l), 0.11)
    rod("Hand", (0.42, 0, 1.85), (0.75, 0, 2.15), 0.09, segs=8)
    sph("Hand", (0.75, 0, 2.15), 0.11)


@toy("WindUpMouse", "Wind-Up Mouse", R_, {"Body": (165, 170, 180), "Ears": (255, 160, 190), "Eyes": (30, 30, 35),
     "Key": (255, 200, 40), "Wheels": (60, 60, 70), "Tail": (255, 160, 190)}, smooth=("Body",))
def b_windupmouse():
    blob("Body", (0, 0.1, 0.65), (0.7, 1.1, 0.6), subdiv=3)
    blob("Body", (0, -0.85, 0.6), (0.4, 0.45, 0.38), subdiv=2)
    cyl("Body", (0, -1.25, 0.55), 0.22, 0.4, axis='Y', segs=10, r2=0.05)
    sph("Ears", (0, -1.48, 0.55), 0.09)
    for s in (1, -1):
        cyl("Ears", (s * 0.38, -0.75, 1.05), 0.3, 0.06, axis='Y', segs=14)
        sph("Eyes", (s * 0.17, -1.2, 0.72), 0.09)
        for y in (-0.5, 0.6):
            cyl("Wheels", (s * 0.6, y, 0.15), 0.15, 0.1, axis='X', segs=10)
    cyl("Key", (0, 1.25, 0.8), 0.06, 0.4, axis='Y', segs=8)
    box("Key", (0, 1.48, 0.8), (0.08, 0.08, 0.7), bev=0.02)
    for s in (1, -1):
        sph("Key", (0, 1.48, 0.8 + s * 0.35), 0.18)
    path("Tail", [(0, 1.1, 0.35), (0.35, 1.4, 0.3), (0.5, 1.6, 0.6), (0.2, 1.7, 0.9)], 0.05)


@toy("JumpRope", "Jump Rope", R_, {"Handle": (220, 40, 45), "Caps": (250, 250, 250), "Rope": (255, 205, 40),
     "Base": (60, 150, 230)})
def b_jumprope():
    box("Base", (0, 0, 0.06), (2.6, 0.9, 0.12), bev=0.04)
    for s in (1, -1):
        cyl("Handle", (s * 1.0, 0, 0.6), 0.14, 0.9, segs=12)
        cyl("Caps", (s * 1.0, 0, 0.13), 0.17, 0.08, segs=12)
        cyl("Caps", (s * 1.0, 0, 1.08), 0.17, 0.1, segs=12)
    pts = arc((0, 0, 1.15), 1.0, 180, 0, 18)
    pts = [(p[0], p[1], 1.15 + (p[2] - 1.15) * 1.5) for p in pts]
    path("Rope", pts, 0.05, segs=6)


@toy("PullAlongPhone", "Pull-Along Toy Phone", R_, {"Body": (220, 40, 45), "Face": (250, 250, 250), "Dial": (255, 205, 40),
     "Eyes": (30, 30, 35), "Handset": (220, 40, 45), "Wheels": (40, 40, 45), "Cord": (40, 110, 220)})
def b_pullalongphone():
    box("Body", (0, 0, 0.75), (1.6, 1.2, 1.0), bev=0.18)
    box("Body", (0, 0.1, 1.33), (1.3, 0.9, 0.25), bev=0.1)
    cyl("Face", (0, -0.61, 0.72), 0.48, 0.04, axis='Y', segs=20)
    torus("Dial", (0, -0.64, 0.72), 0.36, 0.05, rot=(90, 0, 0), seg=20, ring=4)
    for k in range(10):
        a = math.radians(-60 + k * 28)
        cyl("Dial", (0.3 * math.cos(a), -0.64, 0.72 + 0.3 * math.sin(a)), 0.06, 0.05, axis='Y', segs=8)
    for s in (1, -1):
        sph("Face", (s * 0.35, -0.55, 1.35), 0.17)
        sph("Eyes", (s * 0.35, -0.68, 1.35), 0.09)
        cyl("Wheels", (s * 0.7, -0.35, 0.22), 0.22, 0.14, axis='X', segs=14)
        cyl("Wheels", (s * 0.7, 0.35, 0.22), 0.22, 0.14, axis='X', segs=14)
        blob("Handset", (s * 0.7, 0.05, 1.68), (0.28, 0.3, 0.2), subdiv=2)
    box("Handset", (0, 0.05, 1.68), (1.2, 0.2, 0.18), bev=0.06)
    for s in (1, -1):
        box("Handset", (s * 0.45, 0.05, 1.53), (0.08, 0.1, 0.25), bev=0)
    path("Cord", [(0, -0.6, 0.4), (0, -0.95, 0.15), (0.3, -1.25, 0.06), (0.1, -1.5, 0.06)], 0.04)
    sph("Dial", (0.1, -1.55, 0.12), 0.12)


@toy("CrayonBox", "Crayon Box", R_, {"Box": (255, 205, 40), "Label": (40, 160, 80), "Red": (225, 40, 45),
     "Blue": (40, 110, 230), "Purple": (150, 70, 200), "Orange": (255, 140, 30), "Pink": (250, 120, 190), "Paper": (250, 250, 250)})
def b_crayonbox():
    box("Box", (0, 0, 0.9), (1.8, 0.8, 1.8), bev=0.05)
    prism("Label", [(-0.6, 0.4), (0.6, 0.4), (0.0, 1.25)], -0.43, -0.39, c=(0, 0, 0.3), rot=(0, 0, 90))
    box("Label", (0, -0.41, 0.35), (1.6, 0.04, 0.35), bev=0)
    cols = ["Red", "Blue", "Purple", "Orange", "Pink", "Red", "Blue"]
    for i, cl in enumerate(cols):
        x = -0.72 + i * 0.24
        h = 0.5 + (0.35 if i % 2 else 0.15)
        y = -0.12 if i % 2 else 0.12
        cyl(cl, (x, y, 1.8 + h / 2), 0.1, h, segs=10)
        cyl("Paper", (x, y, 1.8 + h * 0.4), 0.105, h * 0.4, segs=10)
        cyl(cl, (x, y, 1.8 + h + 0.12), 0.1, 0.24, r2=0.02, segs=10)


@toy("SnowmanKit", "Mini Snowman Kit", R_, {"Snow": (245, 248, 255), "Coal": (35, 35, 40), "Carrot": (255, 130, 30),
     "Scarf": (220, 40, 45), "Hat": (40, 40, 45), "Band": (40, 150, 70), "Stand": (190, 140, 90)}, smooth=("Snow",))
def b_snowmankit():
    cyl("Stand", (0, 0, 0.1), 1.0, 0.2, segs=20)
    sph("Snow", (0, 0, 0.85), 0.75, subdiv=3)
    sph("Snow", (0, 0, 1.85), 0.52, subdiv=3)
    sph("Snow", (0, 0, 2.6), 0.4, subdiv=3)
    for z in (0.75, 1.05, 1.85):
        sph("Coal", (0, -0.72 if z < 1.2 else -0.5, z), 0.07, subdiv=1)
    for s in (1, -1):
        sph("Coal", (s * 0.14, -0.35, 2.7), 0.06, subdiv=1)
        rod("Coal", (s * 0.45, 0, 1.95), (s * 1.0, 0, 2.3), 0.04, segs=6)
    cyl("Carrot", (0, -0.55, 2.6), 0.07, 0.4, axis='Y', segs=8, r2=0.0)
    torus("Scarf", (0, 0, 2.25), 0.36, 0.1, seg=16, ring=5)
    box("Scarf", (0.22, -0.3, 2.0), (0.16, 0.08, 0.45), (0, 10, 0), bev=0.03)
    cyl("Hat", (0, 0, 2.95), 0.42, 0.06, segs=16)
    cyl("Hat", (0, 0, 3.2), 0.28, 0.5, segs=16)
    cyl("Band", (0, 0, 3.02), 0.29, 0.1, segs=16)
