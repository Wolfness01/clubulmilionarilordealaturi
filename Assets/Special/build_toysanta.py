# SM_Toy_Special_ToySanta: wind-up toy Santa on a round stand, round belly, fluffy beard, waving right arm,
# little sack of presents, gold wind-up key in his back. Special rarity (Santa event). Uses toy_lib.py, faces -Y.
NAME = "SM_Toy_Special_ToySanta"
COLLECTION = "Toy_ToySanta"
SMOOTH = ("Red", "White", "Skin", "Black", "Sack", "Cheek")
COLORS = {
    "Red":   (205, 25, 35),
    "White": (245, 245, 240),
    "Skin":  (240, 190, 160),
    "Black": (28, 26, 30),
    "Gold":  (255, 200, 50),
    "Sack":  (140, 95, 55),
    "Cheek": (240, 120, 120),
    "Base":  (40, 120, 60),
    "GiftBlue": (60, 140, 255),
}
NEON = ()
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
from mathutils import Vector as _V


def seg(part, a, b, r, segs=10):
    a, b = _V(a), _V(b)
    d = b - a
    rot = _V((0, 0, 1)).rotation_difference(d.normalized()).to_euler()
    cyl(part, tuple((a + b) / 2), r, d.length + r, rot=tuple(math.degrees(x) for x in rot), segs=segs)


cyl("Base", (0, 0, 0.1), 1.25, 0.2, segs=20)                              # stand
torus("Gold", (0, 0, 0.2), 1.25, 0.05, seg=20, ring=4)
for sx in (1, -1):
    blob("Black", (0.34 * sx, -0.12, 0.38), (0.3, 0.42, 0.22), subdiv=2)   # boots
    cyl("Red", (0.33 * sx, 0, 0.75), 0.24, 0.6, segs=10)                    # legs
    torus("White", (0.33 * sx, 0, 0.55), 0.24, 0.07, seg=12, ring=4)       # boot fur
blob("Red", (0, 0, 1.55), (0.85, 0.75, 0.8))                              # round belly
torus("White", (0, 0, 0.98), 0.7, 0.12, seg=16, ring=4)                   # coat hem fur
blob("Black", (0, 0, 1.5), (0.87, 0.77, 0.12), subdiv=2)                  # belt
box("Gold", (0, -0.78, 1.5), (0.32, 0.06, 0.24), bev=0.02)                # buckle
blob("Gold", (0, -0.68, 1.85), (0.06, 0.04, 0.06), subdiv=1)              # buttons
blob("Gold", (0, -0.58, 2.05), (0.06, 0.04, 0.06), subdiv=1)
blob("Skin", (0, -0.05, 2.6), (0.45, 0.42, 0.45), subdiv=2)                         # head
blob("White", (0, -0.3, 2.33), (0.46, 0.25, 0.42), subdiv=2)                        # beard
for sx in (1, -1):
    blob("White", (0.15 * sx, -0.43, 2.55), (0.17, 0.08, 0.08), rot=(0, -15 * sx, 0), subdiv=2)  # mustache
    blob("Cheek", (0.25 * sx, -0.36, 2.66), (0.08, 0.04, 0.06), subdiv=1)
    blob("Black", (0.15 * sx, -0.4, 2.79), (0.05, 0.03, 0.07), subdiv=1)   # eyes
    blob("White", (0.16 * sx, -0.4, 2.89), (0.09, 0.03, 0.03), subdiv=1)   # brows
blob("Cheek", (0, -0.47, 2.66), (0.08, 0.06, 0.07), subdiv=2)             # nose
torus("White", (0, -0.02, 2.95), 0.4, 0.1, seg=16, ring=5)                # hat brim
cyl("Red", (0, 0.12, 3.2), 0.38, 0.6, rot=(-30, 0, 0), r2=0.08, segs=12)  # hat, tip leans back
blob("White", (0, 0.32, 3.47), (0.13, 0.13, 0.13), subdiv=2)              # pompom
# right arm (Blender -X) waving up, left arm (+X) down holding the sack
seg("Red", (-0.72, 0, 1.95), (-1.0, -0.08, 2.55), 0.17)
torus("White", (-1.02, -0.09, 2.6), 0.15, 0.05, rot=(0, -25, 0), seg=10, ring=4)
blob("White", (-1.06, -0.1, 2.76), (0.15, 0.12, 0.16), subdiv=2)          # mitten
seg("Red", (0.72, 0, 1.95), (0.92, 0.1, 1.45), 0.17)
torus("White", (0.93, 0.1, 1.4), 0.15, 0.05, rot=(0, 20, 0), seg=10, ring=4)
blob("White", (0.95, 0.12, 1.28), (0.15, 0.12, 0.15), subdiv=2)
blob("Sack", (0.85, 0.5, 1.15), (0.42, 0.38, 0.5), subdiv=2)                        # sack
blob("Gold", (0.88, 0.5, 1.62), (0.14, 0.14, 0.08), subdiv=1)             # tie
box("GiftBlue", (0.8, 0.45, 1.8), (0.3, 0.3, 0.3), rot=(10, 0, 20), bev=0.03)  # present peeking out
box("Gold", (0.8, 0.45, 1.8), (0.32, 0.08, 0.32), rot=(10, 0, 20), bev=0)
# wind-up key in the back
cyl("Gold", (0, 0.85, 1.6), 0.06, 0.4, axis='Y', segs=8)
for sx in (1, -1):
    torus("Gold", (0.2 * sx, 1.08, 1.6), 0.17, 0.05, rot=(90, 0, 0), seg=12, ring=4)
blob("Gold", (0, 1.08, 1.6), (0.08, 0.08, 0.08), subdiv=1)
finalize()
