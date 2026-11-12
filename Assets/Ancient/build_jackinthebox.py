# SM_Toy_Ancient_JackInTheBox: classic jack-in-the-box with a jester popping out on a spring (toy #93, Ancient).
# Uses Assets/_Shared/toy_lib.py. Jester faces Blender -Y.
NAME = "SM_Toy_Ancient_JackInTheBox"
COLLECTION = "Toy_JackInTheBox"
SMOOTH = ("Skin", "Nose")
COLORS = {
    "Red":    (215, 35, 45),     # box panels + hat side
    "Blue":   (40, 100, 220),
    "Yellow": (255, 205, 40),    # box trim, hat bells
    "Spring": (200, 205, 215),
    "Skin":   (250, 225, 205),   # jester face
    "Nose":   (230, 30, 40),
    "Eyes":   (25, 22, 28),
    "Collar": (245, 245, 245),   # white ruffle collar
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

S = 1.6
box("Yellow", (0, 0, S / 2), (S + 0.06, S + 0.06, S + 0.06), bev=0.08)       # box frame
for (c, s, part) in (((0, -S / 2 - 0.02, S / 2), (S - 0.2, 0.04, S - 0.2), "Red"), ((0, S / 2 + 0.02, S / 2), (S - 0.2, 0.04, S - 0.2), "Blue"),
                     ((-S / 2 - 0.02, 0, S / 2), (0.04, S - 0.2, S - 0.2), "Blue"), ((S / 2 + 0.02, 0, S / 2), (0.04, S - 0.2, S - 0.2), "Red")):
    box(part, c, s, bev=0)                                                    # coloured panels
box("Yellow", (0, -S / 2 - 0.05, S / 2), (0.5, 0.04, 0.5), (0, 45, 0), bev=0)   # star-ish diamond on the front
# open lid hinged at the back
box("Red", (0, S / 2 + 0.05, S + S / 2 - 0.05), (S + 0.06, 0.1, S), (-8, 0, 0), bev=0.05)
# crank on the side
cyl("Spring", (S / 2 + 0.15, 0, S / 2), 0.05, 0.3, axis='X', segs=8)
box("Spring", (S / 2 + 0.3, 0, S / 2 - 0.2), (0.06, 0.06, 0.45), bev=0)
cyl("Red", (S / 2 + 0.38, 0, S / 2 - 0.42), 0.07, 0.2, axis='X', segs=8)
# spring coming out of the box
for k in range(6):
    torus("Spring", (0, 0, S + 0.05 + 0.13 * k), 0.25, 0.04, seg=12, ring=4)
# jester: ruffle collar, head, hat with bells
for k in range(10):
    a = 2 * _m.pi * k / 10
    blob("Collar", (0.38 * _m.cos(a), 0.38 * _m.sin(a), S + 0.85), (0.2, 0.2, 0.1), subdiv=1)
blob("Skin", (0, 0, S + 1.3), (0.48, 0.45, 0.5))
blob("Nose", (0, -0.47, S + 1.28), (0.1, 0.08, 0.1), subdiv=2)
for sx in (1, -1):
    blob("Eyes", (0.17 * sx, -0.4, S + 1.42), (0.06, 0.04, 0.08), subdiv=1)
    blob("Nose", (0.3 * sx, -0.35, S + 1.18), (0.09, 0.04, 0.06), subdiv=1)      # rosy cheeks
box("Nose", (0, -0.44, S + 1.1), (0.3, 0.03, 0.05), bev=0)                       # grin
# two-point jester hat flopping out to the sides
for sx, part in ((1, "Red"), (-1, "Blue")):
    cyl(part, (0.4 * sx, 0, S + 1.85), 0.25, 0.85, rot=(0, 60 * sx, 0), r2=0.04, segs=10)   # points flop outward
    blob("Yellow", (0.8 * sx, 0, S + 2.0), (0.12, 0.12, 0.12), subdiv=2)     # bells
blob("Red", (0, 0, S + 1.68), (0.42, 0.4, 0.2), subdiv=2)                    # hat band
finalize()
