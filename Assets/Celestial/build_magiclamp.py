# SM_Toy_Celestial_MagicLamp: golden genie oil lamp on a purple cushion with magic smoke swirling out
# (toy #85, Celestial). Uses Assets/_Shared/toy_lib.py. Spout points Blender -Y.
# Golden lamp: give it a GoldColor override in Studio so the Gold mutation still stands out.
NAME = "SM_Toy_Celestial_MagicLamp"
COLLECTION = "Toy_MagicLamp"
SCALE = 0.95
SMOOTH = ("Lamp", "Smoke", "Cushion")
COLORS = {
    "Lamp":    (235, 180, 50),    # golden lamp
    "Gems":    (220, 30, 70),     # ruby gems
    "Cushion": (110, 40, 160),    # purple velvet cushion
    "Tassel":  (245, 200, 70),    # gold tassels + trim
    "Smoke":   (190, 120, 255),   # magic smoke (Neon + transparency in Studio)
    "Sparkle": (255, 240, 160),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

box("Cushion", (0, 0, 0.3), (2.3, 2.0, 0.6), bev=0.28)                    # cushion
for sx in (1, -1):
    for sy in (1, -1):
        cyl("Tassel", (1.1 * sx, 0.95 * sy, 0.2), 0.04, 0.25, segs=6)     # tassel cords
        blob("Tassel", (1.15 * sx, 1.0 * sy, 0.05), (0.08, 0.08, 0.1), subdiv=1)
torus("Tassel", (0, 0, 0.6), 0.75, 0.03, seg=20, ring=3)                   # gold trim ring on the cushion
# lamp body
Z = 0.9
blob("Lamp", (0, 0.1, Z + 0.25), (0.75, 0.6, 0.38))                       # bowl
cyl("Lamp", (0, 0.1, Z - 0.05), 0.35, 0.2, segs=14, r2=0.45)              # foot
cyl("Lamp", (0, 0.1, Z + 0.62), 0.32, 0.18, segs=14, r2=0.22)             # neck
blob("Lamp", (0, 0.1, Z + 0.78), (0.18, 0.18, 0.14), subdiv=2)            # lid knob
cyl("Lamp", (0, -0.75, Z + 0.45), 0.13, 0.9, rot=(60, 0, 0), r2=0.06, segs=10)    # spout (forward and up)
torus("Lamp", (0, 0.85, Z + 0.3), 0.28, 0.06, rot=(0, 90, 0), seg=14, ring=4)    # handle
blob("Gems", (0.0, -0.48, Z + 0.3), (0.1, 0.05, 0.1), subdiv=1)
for sx in (1, -1):
    blob("Gems", (0.6 * sx, 0.1, Z + 0.3), (0.05, 0.08, 0.08), subdiv=1)
# smoke curling up out of the spout
for k in range(9):
    t = k / 8
    a = t * 2.4 * _m.pi
    x = 0.45 * t * _m.sin(a)
    y = -1.15 + 0.4 * t + 0.3 * t * _m.cos(a)
    z = Z + 0.85 + 2.0 * t
    r = 0.14 + 0.22 * t
    blob("Smoke", (x, y, z), (r, r, r * 0.9), subdiv=2)
for (x, y, z) in ((0.5, -0.7, 2.6), (-0.4, -0.5, 3.1), (0.2, -1.1, 3.5)):
    blob("Sparkle", (x, y, z), (0.07, 0.07, 0.07), subdiv=1)
finalize()
