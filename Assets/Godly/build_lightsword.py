# SM_Toy_Godly_LightSword: glowing light sword, no stand: planted tip-down on the pod and leaning ~15 deg
# (toy #65, Godly). Original design (not a famous saber hilt). Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Godly_LightSword"
COLLECTION = "Toy_LightSword"
SMOOTH = ("Blade", "Core")
COLORS = {
    "Blade": (60, 200, 255),     # glowing cyan blade (Neon in Studio)
    "Core":  (220, 250, 255),    # bright inner core
    "Hilt":  (190, 195, 205),    # silver hilt
    "Grip":  (35, 35, 42),       # black grip
    "Gold":  (235, 185, 50),     # guard accents
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

TILT = 15                                          # lean (rotation about Y), pivot at the blade tip on the pad
def P(z, x=0.0):
    """Point at distance z along the sword axis (and x across it) -> world."""
    a = _m.radians(TILT)
    return (x * _m.cos(a) + z * _m.sin(a), 0.0, -x * _m.sin(a) + z * _m.cos(a))
R = (0, TILT, 0)

blob("Blade", P(0.14), (0.12, 0.12, 0.14), R, subdiv=2)          # rounded tip touching the pad
cyl("Blade", P(1.4), 0.12, 2.5, rot=R, segs=14)                    # blade (tip down)
cyl("Core", P(1.42), 0.06, 2.45, rot=R, segs=10)                   # inner core
box("Gold", P(2.68), (0.75, 0.16, 0.08), R, bev=0.02)              # small crossguard
for sx in (1, -1):
    box("Gold", P(2.62, 0.38 * sx), (0.08, 0.14, 0.18), R, bev=0.02)
cyl("Hilt", P(2.8), 0.15, 0.18, rot=R, segs=12)                    # emitter
cyl("Grip", P(3.15), 0.13, 0.55, rot=R, segs=12)                   # grip
for z in (3.0, 3.15, 3.3):
    torus("Hilt", P(z), 0.135, 0.02, rot=R, seg=12, ring=3)
cyl("Hilt", P(3.5), 0.15, 0.2, rot=R, segs=12)                     # pommel
finalize()
