# SM_Toy_Rare_Kite: diamond kite on a display pole, with a bow-tied tail (toy #16, Rare).
# Uses Assets/_Shared/toy_lib.py. Kite face points Blender -Y.
NAME = "SM_Toy_Rare_Kite"
COLLECTION = "Toy_Kite"
COLORS = {
    "SailA": (220, 35, 45),     # red quarters
    "SailB": (255, 205, 40),    # yellow quarters
    "Frame": (120, 80, 40),     # wooden cross sticks
    "Tail":  (40, 120, 220),    # blue tail ribbon
    "Bows":  (245, 245, 245),   # white bows on the tail
    "Stand": (70, 72, 80),      # display base + pole
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

# kite diamond in the XZ plane: prism points are (y, z) and rot (0,0,90) maps y -> -x
TOP, BOT, MID, W = 3.75, 1.25, 3.0, 0.85     # top tip, bottom tip, cross height, half width
quarters = [
    ("SailA", [(0, MID), (0, TOP), (-W, MID)]),   # upper right (x = +W side after rot)
    ("SailB", [(0, MID), (W, MID), (0, TOP)]),    # upper left
    ("SailB", [(0, MID), (-W, MID), (0, BOT)]),   # lower right
    ("SailA", [(0, MID), (0, BOT), (W, MID)]),    # lower left
]
for part, pts in quarters:
    prism(part, pts, -0.03, 0.03, c=(0, 0, 0), rot=(0, 0, 90))
box("Frame", (0, -0.06, (TOP + BOT) / 2), (0.07, 0.05, TOP - BOT), bev=0)      # spine
box("Frame", (0, -0.06, MID), (2 * W, 0.05, 0.07), bev=0)                       # cross stick
# tail: zig-zag ribbon down to the base with bows
pts = [(0, BOT), (0.25, 1.0), (-0.2, 0.75), (0.22, 0.5), (0.0, 0.3)]
import math as _m
for (x1, z1), (x2, z2) in zip(pts, pts[1:]):
    L = _m.hypot(x2 - x1, z2 - z1)
    ang = _m.degrees(_m.atan2(x2 - x1, z2 - z1))
    box("Tail", ((x1 + x2) / 2, -0.05, (z1 + z2) / 2), (0.08, 0.04, L), (0, ang, 0), bev=0)
for (x, z) in pts[1:-1]:
    for s in (1, -1):
        box("Bows", (x + 0.1 * s, -0.07, z), (0.16, 0.04, 0.12), (0, 30 * s, 0), bev=0)
# display stand behind the kite
cyl("Stand", (0, 0.3, 0.08), 0.55, 0.16, segs=16)
box("Stand", (0, 0.18, 1.6), (0.08, 0.08, 3.0), (-4, 0, 0), bev=0)
finalize()
