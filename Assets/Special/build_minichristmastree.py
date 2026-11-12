# SM_Toy_Special_MiniChristmasTree: little decorated tree in a red pot: three green tiers, gold tinsel, coloured bulbs,
# a gold star on top and two wrapped presents underneath (Star + Bulb* -> Neon in Studio). Special rarity. toy_lib.py, faces -Y.
NAME = "SM_Toy_Special_MiniChristmasTree"
COLLECTION = "Toy_MiniChristmasTree"
SMOOTH = ("BulbRed", "BulbBlue", "BulbGold", "BulbPink")
COLORS = {
    "Pot":      (200, 30, 40),
    "Gold":     (255, 200, 50),
    "Trunk":    (110, 70, 40),
    "Tree":     (30, 120, 60),
    "Tinsel":   (255, 215, 90),
    "BulbRed":  (235, 40, 50),
    "BulbBlue": (60, 140, 255),
    "BulbGold": (255, 190, 40),
    "BulbPink": (255, 100, 200),
    "Star":     (255, 220, 60),
    "GiftA":    (60, 140, 255),
    "GiftB":    (160, 70, 230),
    "Ribbon":   (255, 255, 255),
}
NEON = ("Star", "BulbRed", "BulbBlue", "BulbGold", "BulbPink")
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

cyl("Pot", (0, 0, 0.3), 0.45, 0.6, r2=0.55, segs=14)                  # pot (narrow bottom)
torus("Gold", (0, 0, 0.6), 0.55, 0.06, seg=16, ring=4)
cyl("Trunk", (0, 0, 0.75), 0.15, 0.4, segs=8)
TIERS = ((1.3, 1.35, 0.5, 1.0), (2.05, 1.05, 0.35, 0.9), (2.75, 0.75, 0.05, 0.9))  # centre z, bottom r, top r, height
for z, r1, r2, h in TIERS:
    cyl("Tree", (0, 0, z), r1, h, r2=r2, segs=12)
torus("Tinsel", (0, 0, 1.3), 0.98, 0.045, rot=(9, 5, 0), seg=18, ring=4)
torus("Tinsel", (0, 0, 2.05), 0.74, 0.04, rot=(-9, 6, 0), seg=16, ring=4)
torus("Tinsel", (0, 0, 2.65), 0.47, 0.035, rot=(8, -6, 0), seg=14, ring=4)
bulbs = ("BulbRed", "BulbBlue", "BulbGold", "BulbPink")
k = 0
for z, r1, r2, h in TIERS:
    z0 = z - h / 2
    for row, frac in ((0, 0.18), (1, 0.62)):
        if z > 2.5 and row == 1:
            continue
        zz = z0 + h * frac
        rr = r1 + (r2 - r1) * frac + 0.04
        n = max(4, int(rr * 6))
        for i in range(n):
            a = 2 * math.pi * (i + 0.5 * row) / n
            blob(bulbs[k % 4], (rr * math.cos(a), rr * math.sin(a), zz), (0.09, 0.09, 0.09), subdiv=2)
            k += 1
# star on top (faces -Y)
pts = []
for i in range(10):
    a = math.radians(90 + 36 * i)
    r = 0.34 if i % 2 == 0 else 0.15
    pts.append((r * math.cos(a), 3.52 + r * math.sin(a)))
prism("Star", pts, -0.05, 0.05, rot=(0, 0, 90))
cyl("Gold", (0, 0, 3.22), 0.04, 0.12, segs=6)
# presents underneath
box("GiftA", (0.78, -0.62, 0.22), (0.45, 0.45, 0.42), rot=(0, 0, 20), bev=0.03)
box("Ribbon", (0.78, -0.62, 0.22), (0.47, 0.1, 0.44), rot=(0, 0, 20), bev=0)
box("Ribbon", (0.78, -0.62, 0.22), (0.1, 0.47, 0.44), rot=(0, 0, 20), bev=0)
box("GiftB", (-0.82, -0.5, 0.18), (0.4, 0.4, 0.34), rot=(0, 0, -15), bev=0.03)
box("Gold", (-0.82, -0.5, 0.18), (0.42, 0.09, 0.36), rot=(0, 0, -15), bev=0)
box("Gold", (-0.82, -0.5, 0.18), (0.09, 0.42, 0.36), rot=(0, 0, -15), bev=0)
finalize()
