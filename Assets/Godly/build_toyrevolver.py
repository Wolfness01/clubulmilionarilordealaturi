# SM_Toy_Godly_ToyRevolver: cowboy cap-gun revolver standing on its grip, no stand (toy #66, Godly).
# Toy look: shiny silver, ivory grip, gold engraving, orange cap-gun tip. Uses Assets/_Shared/toy_lib.py.
# Barrel points Blender -Y.
NAME = "SM_Toy_Godly_ToyRevolver"
COLLECTION = "Toy_ToyRevolver"
COLORS = {
    "Metal":  (200, 205, 215),   # silver frame, barrel, cylinder
    "Grip":   (240, 230, 200),   # ivory grip
    "Gold":   (235, 185, 50),    # engraving, screws
    "Dark":   (45, 45, 52),      # trigger, hammer, holes
    "Tip":    (255, 110, 30),    # orange cap-gun tip
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

Z = 1.9                                                              # barrel line height
box("Grip", (0, 0.75, 0.75), (0.42, 0.6, 1.5), (-15, 0, 0), bev=0.15)   # grip, standing on its butt
for sx in (1, -1):
    cyl("Gold", (0.22 * sx, 0.72, 0.85), 0.07, 0.03, axis='X', segs=8)  # grip screws
box("Metal", (0, 0.35, Z - 0.05), (0.38, 0.95, 0.6), bev=0.08)      # frame
cyl("Metal", (0, -0.15, Z), 0.36, 0.55, axis='Y', segs=6)           # cylinder (hex)
for k in range(6):
    a = 2 * _m.pi * k / 6
    cyl("Dark", (0.2 * _m.cos(a), -0.44, Z + 0.2 * _m.sin(a)), 0.06, 0.02, axis='Y', segs=6)   # chambers
cyl("Metal", (0, -1.0, Z + 0.08), 0.12, 1.3, axis='Y', segs=12)     # barrel
box("Metal", (0, -1.0, Z - 0.08), (0.14, 1.3, 0.12), bev=0.02)      # ejector rod housing
box("Metal", (0, -1.55, Z + 0.24), (0.05, 0.08, 0.1), bev=0)        # front sight
cyl("Tip", (0, -1.68, Z + 0.08), 0.13, 0.08, axis='Y', segs=12)     # orange tip
box("Dark", (0, 0.7, Z + 0.35), (0.12, 0.25, 0.25), (30, 0, 0), bev=0.02)   # hammer
box("Dark", (0, 0.25, Z - 0.48), (0.08, 0.1, 0.25), (15, 0, 0), bev=0)      # trigger
torus("Metal", (0, 0.25, Z - 0.5), 0.2, 0.03, rot=(0, 90, 0), seg=12, ring=3)   # trigger guard
for y in (-0.6, -1.2):
    box("Gold", (0.13, y, Z + 0.08), (0.02, 0.35, 0.05), bev=0)     # gold engraving lines on the barrel
finalize()
