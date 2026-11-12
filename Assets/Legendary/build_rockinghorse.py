# SM_Toy_Legendary_RockingHorse: classic painted rocking horse with red saddle on curved rockers
# (toy #46, Legendary). Uses Assets/_Shared/toy_lib.py. Head points Blender -Y.
NAME = "SM_Toy_Legendary_RockingHorse"
COLLECTION = "Toy_RockingHorse"
SCALE = 0.9
COLORS = {
    "Horse":   (245, 238, 225),  # cream painted horse
    "Dapples": (190, 185, 180),  # grey dapples
    "Mane":    (110, 70, 40),    # brown mane + tail
    "Saddle":  (205, 35, 40),    # red saddle, bridle
    "Gold":    (235, 185, 50),   # stirrups, saddle trim, handle
    "Rockers": (170, 45, 40),    # dark red rockers
    "Eyes":    (22, 20, 26),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

# rockers: two curved runners made of short segments on an arc
ARC_R, ARC_CZ = 4.0, 4.15
for sx in (1, -1):
    for k in range(12):
        a1 = _m.radians(-28 + k * 56 / 12)
        a2 = _m.radians(-28 + (k + 1) * 56 / 12)
        y1, z1 = ARC_R * _m.sin(a1), ARC_CZ - ARC_R * _m.cos(a1)
        y2, z2 = ARC_R * _m.sin(a2), ARC_CZ - ARC_R * _m.cos(a2)
        L = _m.hypot(y2 - y1, z2 - z1)
        box("Rockers", (0.55 * sx, (y1 + y2) / 2, (z1 + z2) / 2 + 0.06), (0.14, L + 0.02, 0.14),
            (_m.degrees(_m.atan2(z2 - z1, y2 - y1)), 0, 0), bev=0)
for y in (-1.1, 0, 1.1):
    box("Rockers", (0, y, 0.25 + 0.04 * abs(y) * 2), (1.2, 0.12, 0.1), bev=0)   # cross bars
# legs angled out onto the rockers
for sx in (1, -1):
    for y in (-0.8, 0.8):
        box("Horse", (0.4 * sx, y, 0.85), (0.18, 0.18, 1.05), (12 * (1 if y < 0 else -1), -10 * sx, 0), bev=0.04)
box("Horse", (0, 0, 1.55), (0.85, 2.0, 0.75), bev=0.25)                       # body
box("Horse", (0, -1.0, 2.15), (0.55, 0.55, 1.0), (-25, 0, 0), bev=0.15)       # neck
box("Horse", (0, -1.45, 2.65), (0.55, 0.95, 0.5), (15, 0, 0), bev=0.15)       # head
for sx in (1, -1):
    box("Horse", (0.17 * sx, -1.15, 3.0), (0.1, 0.12, 0.25), bev=0.02)        # ears
    blob("Eyes", (0.28 * sx, -1.55, 2.78), (0.04, 0.06, 0.06), subdiv=1)
    box("Gold", (0.1 * sx, -1.4, 2.62), (0.62, 0.05, 0.05), (0, 0, 90), bev=0)   # handle bar through the head
    box("Saddle", (0.29 * sx, -1.45, 2.62), (0.02, 0.6, 0.06), bev=0)         # bridle
for (y, z) in ((-0.65, 2.6), (-0.85, 2.85), (-1.05, 3.0)):
    box("Mane", (0, y, z), (0.2, 0.3, 0.35), (-25, 0, 0), bev=0.05)           # mane tufts
box("Mane", (0, 1.15, 1.45), (0.18, 0.35, 0.8), (35, 0, 0), bev=0.05)         # tail
box("Saddle", (0, 0.05, 1.98), (0.95, 0.8, 0.14), bev=0.06)                    # saddle
box("Gold", (0, 0.05, 2.06), (0.97, 0.82, 0.03), bev=0)
for sx in (1, -1):
    box("Saddle", (0.46 * sx, 0.05, 1.7), (0.04, 0.12, 0.55), bev=0)           # stirrup straps
    box("Gold", (0.47 * sx, 0.05, 1.38), (0.06, 0.25, 0.08), bev=0)            # stirrups
for (x, y, z) in ((0.43, -0.4, 1.5), (-0.43, 0.5, 1.6), (0.43, 0.6, 1.35), (-0.43, -0.5, 1.4)):
    blob("Dapples", (x, y, z), (0.03, 0.15, 0.12), subdiv=1)
finalize()
