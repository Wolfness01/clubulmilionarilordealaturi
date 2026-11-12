# SM_Toy_Epic_Crossbow: toy crossbow with a foam bolt, resting on a little display stand (toy #37, Epic).
# Uses Assets/_Shared/toy_lib.py. Points Blender -Y, tilted up a little.
NAME = "SM_Toy_Epic_Crossbow"
COLLECTION = "Toy_Crossbow"
COLORS = {
    "Stock":  (150, 95, 50),     # wooden stock
    "Limbs":  (45, 45, 55),      # bow arms
    "String": (245, 245, 245),
    "Trim":   (230, 180, 40),    # yellow-gold fittings
    "Bolt":   (255, 120, 30),    # orange foam bolt
    "Tip":    (40, 120, 230),    # blue foam tip + fletching
    "Stand":  (70, 72, 80),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

T = -8                        # nose-up tilt (degrees about X)
def P(y, z):
    r = _m.radians(T)
    return (y * _m.cos(r) - (z - 1.2) * _m.sin(r), 1.2 + y * _m.sin(r) + (z - 1.2) * _m.cos(r))
def B(part, x, y, z, s, rot=(0, 0, 0), bev=0.03):
    yy, zz = P(y, z)
    box(part, (x, yy, zz), s, (rot[0] + T, rot[1], rot[2]), bev=bev)

# stand
box("Stand", (0, 0, 0.1), (1.6, 2.4, 0.2), bev=0.05)
for y in (-0.6, 0.7):
    box("Stand", (0, y, 0.6), (0.14, 0.14, 1.0 - 0.06 * y), bev=0)
# crossbow body
B("Stock", 0, 0.2, 1.2, (0.3, 2.6, 0.28), bev=0.06)                  # tiller
B("Stock", 0, 1.25, 1.0, (0.32, 0.6, 0.55), bev=0.08)                # butt
B("Stock", 0, 0.75, 0.88, (0.22, 0.2, 0.45), (20, 0, 0), bev=0.04)   # grip
B("Trim", 0, 0.6, 0.98, (0.06, 0.25, 0.04), bev=0)                   # trigger guard
B("Trim", 0, -1.0, 1.2, (0.4, 0.2, 0.36), bev=0.04)                  # front fitting
# bow limbs swept back, string to the nut
for sx in (1, -1):
    B("Limbs", 0.75 * sx, -0.85, 1.22, (1.3, 0.14, 0.12), (0, 0, 18 * sx), bev=0.03)   # swept back
    B("Trim", 1.38 * sx, -0.65, 1.22, (0.1, 0.12, 0.14), bev=0)      # limb tips
    ang = _m.degrees(_m.atan2(0.75, 1.38))
    B("String", 0.69 * sx, -0.27, 1.27, (1.56, 0.03, 0.03), (0, 0, -ang * sx), bev=0)
B("Trim", 0, 0.1, 1.32, (0.22, 0.14, 0.06), bev=0)                   # nut
# foam bolt in the groove
yy, zz = P(-0.55, 1.4)
cyl("Bolt", (0, yy, zz), 0.08, 1.4, axis='Y', rot=(T, 0, 0), segs=8)
yy, zz = P(-1.32, 1.4)
blob("Tip", (0, yy, zz), (0.13, 0.15, 0.13), subdiv=2)
for a in (0, 120, 240):
    yy, zz = P(0.05, 1.4)
    B("Tip", 0.0, 0.05, 1.4, (0.02, 0.25, 0.18), (0, a, 0), bev=0)    # fletching
finalize()
