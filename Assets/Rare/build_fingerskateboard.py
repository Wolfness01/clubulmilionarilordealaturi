# SM_Toy_Rare_FingerSkateboard: finger skateboard on a mini wooden ramp (toy #22, Rare). Generic, no brand.
# Uses Assets/_Shared/toy_lib.py. The board is scaled up to pod size and tilted on the ramp so it reads.
NAME = "SM_Toy_Rare_FingerSkateboard"
COLLECTION = "Toy_FingerSkateboard"
COLORS = {
    "Ramp":   (195, 145, 85),   # wooden ramp
    "Grip":   (30, 30, 36),     # black grip tape (deck top)
    "Deck":   (0, 175, 200),    # teal deck sides/bottom
    "Flames": (255, 120, 30),   # orange graphic on the deck edge
    "Trucks": (190, 195, 205),  # silver trucks
    "Wheels": (255, 215, 40),   # yellow wheels
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m
from mathutils import Vector, Matrix

# ramp: a wedge (triangle in YZ extruded along X) rising toward +Y
prism("Ramp", [(-1.6, 0), (1.6, 0), (1.6, 1.15)], -0.9, 0.9)
box("Ramp", (0, 1.7, 0.6), (1.8, 0.2, 1.2), bev=0.03)                  # back wall of the ramp
# board resting on the slope
slope = _m.degrees(_m.atan2(1.15, 3.2))
R = Matrix.Rotation(_m.radians(slope), 3, 'X')
def P(local):
    """Board-local point -> world (board lies along Y, tilted up the ramp)."""
    v = R @ Vector(local)
    surf = 1.15 * (0.1 + 1.6) / 3.2 + 0.0
    return tuple(v + Vector((0, 0.1, surf)))
H = 0.42                                    # wheels+trucks height under the deck
for part, c, s in (("Deck", (0, 0, H + 0.06), (0.9, 2.6, 0.1)),
                   ("Grip", (0, 0, H + 0.12), (0.86, 2.5, 0.03)),
                   ("Flames", (0.455, 0, H + 0.06), (0.01, 1.4, 0.06)),
                   ("Flames", (-0.455, 0, H + 0.06), (0.01, 1.4, 0.06))):
    box(part, P(c), s, (slope, 0, 0), bev=0.02 if part == "Deck" else 0)
for ys, kick in ((1.45, 22), (-1.45, -22)):                               # kicktails
    box("Deck", P((0, ys, H + 0.13)), (0.84, 0.45, 0.1), (slope + kick, 0, 0), bev=0.03)
    box("Grip", P((0, ys, H + 0.19)), (0.8, 0.42, 0.03), (slope + kick, 0, 0), bev=0)
for ys in (0.85, -0.85):
    box("Trucks", P((0, ys, H - 0.1)), (0.75, 0.16, 0.12), (slope, 0, 0), bev=0.02)
    for sx in (1, -1):
        cyl("Wheels", P((0.36 * sx, ys, H - 0.24)), 0.17, 0.16, axis='X', rot=(slope, 0, 0), segs=12)
finalize()
