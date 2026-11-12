# SM_Toy_Godly_Superhero: original caped superhero action figure, hands on hips, on a star display base
# (toy #58 "Superhero Action Figure", Godly). Original colours/emblem (teal suit, orange cape, gold star).
# Uses Assets/_Shared/toy_lib.py. Faces Blender -Y.
NAME = "SM_Toy_Godly_Superhero"
COLLECTION = "Toy_Superhero"
COLORS = {
    "Suit":   (0, 165, 170),     # teal suit
    "Cape":   (255, 120, 30),    # orange cape + boots + gloves
    "Gold":   (245, 195, 50),    # belt, star emblem, base star
    "Skin":   (238, 192, 160),
    "Mask":   (25, 25, 32),      # mask + hair
    "Eyes":   (250, 250, 250),
    "Base":   (45, 45, 55),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

def star(part, c, r_out, r_in, x0, x1, rot=(0, 0, 90)):
    pts = []
    for k in range(10):
        a = _m.pi / 2 + k * _m.pi / 5
        r = r_out if k % 2 == 0 else r_in
        pts.append((r * _m.cos(a), r * _m.sin(a)))
    prism(part, pts, x0, x1, c=c, rot=rot)

cyl("Base", (0, 0, 0.12), 0.95, 0.24, segs=20)                                  # display base
star("Gold", (0, 0, 0.24), 0.7, 0.3, 0.0, 0.03, rot=(0, -90, 0))               # gold star lying flat on the base
for sx in (1, -1):
    box("Cape", (0.25 * sx, -0.05, 0.42), (0.3, 0.48, 0.32), bev=0.06)          # boots
    box("Suit", (0.25 * sx, 0, 1.05), (0.28, 0.3, 1.05), bev=0.06)              # legs
    box("Suit", (0.58 * sx, 0, 2.3), (0.24, 0.26, 0.6), (0, -10 * sx, 0), bev=0.05)    # upper arms, slightly out
    box("Suit", (0.66 * sx, -0.02, 1.85), (0.22, 0.24, 0.45), (0, -4 * sx, 0), bev=0.05)   # forearms
    box("Cape", (0.67 * sx, -0.02, 1.55), (0.25, 0.27, 0.22), bev=0.05)         # gloved fists
box("Suit", (0, 0, 1.75), (0.72, 0.38, 0.5), bev=0.08)                          # hips
box("Gold", (0, 0, 1.98), (0.74, 0.4, 0.1), bev=0.02)                           # belt
box("Suit", (0, 0, 2.38), (0.9, 0.42, 0.75), bev=0.12)                          # chest
star("Gold", (0, -0.23, 2.42), 0.22, 0.09, -0.02, 0.02)                         # chest emblem
box("Skin", (0, 0, 2.86), (0.2, 0.2, 0.18), bev=0.03)                           # neck
blob("Skin", (0, 0, 3.15), (0.3, 0.3, 0.34))                                    # head
blob("Mask", (0, 0.04, 3.3), (0.31, 0.3, 0.22), subdiv=2)                       # hair
box("Mask", (0, -0.26, 3.18), (0.5, 0.06, 0.12), bev=0.02)                      # eye mask
for sx in (1, -1):
    box("Eyes", (0.11 * sx, -0.3, 3.18), (0.08, 0.02, 0.05), bev=0)
# cape flowing behind
prism("Cape", [(-0.1, 2.75), (0.3, 2.75), (0.65, 0.55), (0.25, 0.35), (-0.15, 0.6)], -0.55, 0.55, c=(0, 0.15, 0), rot=(0, 0, 0))
finalize()
