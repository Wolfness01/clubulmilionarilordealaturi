# SM_Toy_Rare_Drum: toy marching drum with zig-zag cords and two crossed drumsticks (toy #19, Rare).
# Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Rare_Drum"
COLLECTION = "Toy_Drum"
COLORS = {
    "Shell":  (210, 35, 40),    # red drum shell
    "Head":   (245, 240, 228),  # drum skin
    "Rim":    (40, 90, 200),    # blue rims
    "Cord":   (250, 250, 250),  # white zig-zag cords
    "Sticks": (205, 160, 100),  # wooden sticks
    "Tips":   (245, 245, 245),  # stick tips
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

R, H = 1.15, 1.25
cyl("Shell", (0, 0, 0.15 + H / 2), R, H, segs=24)
cyl("Rim", (0, 0, 0.12), R + 0.06, 0.24, segs=24)                  # bottom rim
cyl("Rim", (0, 0, 0.15 + H), R + 0.06, 0.24, segs=24)              # top rim
cyl("Head", (0, 0, 0.15 + H + 0.1), R - 0.02, 0.06, segs=24)       # drum skin (just above the rim)
# zig-zag cords between the rims
K = 10
z0, z1 = 0.3, 0.15 + H - 0.15
for k in range(K):
    a1 = 2 * _m.pi * k / K
    a2 = 2 * _m.pi * (k + 0.5) / K
    for (aa, za), (ab, zb) in (((a1, z0), (a2, z1)), ((a2, z1), (a1 + 2 * _m.pi / K, z0))):
        xa, ya = (R + 0.02) * _m.cos(aa), (R + 0.02) * _m.sin(aa)
        xb, yb = (R + 0.02) * _m.cos(ab), (R + 0.02) * _m.sin(ab)
        L = _m.dist((xa, ya, za), (xb, yb, zb))
        mid = ((xa + xb) / 2, (ya + yb) / 2, (za + zb) / 2)
        # orient along the cord: yaw to the tangent, then tilt
        yaw = _m.degrees(_m.atan2(yb - ya, xb - xa))
        horiz = _m.hypot(xb - xa, yb - ya)
        pitch = _m.degrees(_m.atan2(zb - za, horiz))
        box("Cord", mid, (L, 0.05, 0.05), (0, -pitch, yaw), bev=0)
# two drumsticks crossed on top
top = 0.15 + H + 0.2
for s in (1, -1):
    box("Sticks", (0.15 * s, -0.1, top + 0.08), (0.09, 2.0, 0.09), (0, 0, 28 * s), bev=0.02)
    blob("Tips", (0.15 * s - 0.94 * _m.sin(_m.radians(28 * s)) * -1, -0.1 + 0.94 * _m.cos(_m.radians(28 * s)) * -1, top + 0.08), (0.11, 0.11, 0.11), subdiv=2)
finalize()
