# SM_Toy_Godly_ElectricGuitar: toy electric guitar on a stand (toy #59 "Electric Guitar Toy", Godly).
# Generic double-cut body, no brand shape. Uses Assets/_Shared/toy_lib.py. Front faces Blender -Y.
NAME = "SM_Toy_Godly_ElectricGuitar"
COLLECTION = "Toy_ElectricGuitar"
COLORS = {
    "Body":    (225, 45, 50),    # red body
    "Guard":   (245, 245, 245),  # white pickguard
    "Neck":    (180, 125, 70),   # maple neck + headstock
    "Fret":    (60, 40, 25),     # dark fretboard
    "Metal":   (200, 205, 215),  # strings, pickups, bridge, tuners
    "Knobs":   (35, 35, 40),
    "Stand":   (40, 40, 48),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

LEAN = 0                                          # stands upright in the cradle (lean breaks the prism rotation order)
def P(x, z, y=0.0):
    r = _m.radians(LEAN)
    return (x, y * _m.cos(r) - z * _m.sin(r), y * _m.sin(r) + z * _m.cos(r) + 0.25)

# stand: A-frame with a cradle
box("Stand", (0, 0.3, 0.06), (1.4, 1.1, 0.12), bev=0.03)
box("Stand", (0, 0.55, 1.2), (0.1, 0.1, 2.4), (-12, 0, 0), bev=0)
box("Stand", (0, -0.05, 0.35), (1.1, 0.25, 0.1), bev=0.02)
# body outline (double cut, offset horns) in the XZ plane via prism rot (0,0,90): points are (y=-x, z)
outline = [(0.0, 0.0), (0.55, 0.05), (0.85, 0.3), (0.85, 0.75), (0.65, 0.95), (0.75, 1.3), (0.55, 1.5),
           (0.3, 1.2), (-0.3, 1.2), (-0.5, 1.6), (-0.75, 1.45), (-0.65, 1.0), (-0.85, 0.75), (-0.85, 0.3), (-0.55, 0.05)]
prism("Body", [(-y, z) for y, z in outline], -0.12, 0.12, c=P(0, 0.0), rot=(LEAN, 0, 90))
prism("Guard", [(-y * 0.75 - 0.05, 0.15 + z * 0.7) for y, z in outline[:9]], -0.13, -0.12, c=P(0, 0.0), rot=(LEAN, 0, 90))
for z in (0.55, 0.9):
    box("Metal", P(0, z, -0.15), (0.55, 0.05, 0.14), (LEAN, 0, 0), bev=0.02)         # pickups
box("Metal", P(0, 0.3, -0.15), (0.5, 0.06, 0.1), (LEAN, 0, 0), bev=0.02)             # bridge
for (x, z) in ((0.45, 0.35), (0.6, 0.55), (0.48, 0.15)):
    cyl("Knobs", P(x, z, -0.16), 0.07, 0.08, axis='Y', rot=(LEAN, 0, 0), segs=10)
# neck, fretboard, headstock
box("Neck", P(0, 2.1, 0.02), (0.24, 0.16, 1.9), (LEAN, 0, 0), bev=0.02)
box("Fret", P(0, 2.1, -0.08), (0.22, 0.04, 1.8), (LEAN, 0, 0), bev=0)
for k in range(8):
    box("Metal", P(0, 1.35 + 0.2 * k, -0.11), (0.22, 0.02, 0.02), (LEAN, 0, 0), bev=0)   # frets
box("Neck", P(0.05, 3.25, 0.02), (0.34, 0.12, 0.5), (LEAN, 0, -8), bev=0.04)          # headstock
for k in range(3):
    for sx in (1, -1):
        cyl("Metal", P(0.05 + 0.2 * sx, 3.1 + 0.15 * k, 0.0), 0.04, 0.12, axis='X', rot=(LEAN, 0, 0), segs=6)   # tuners
for k in range(6):
    x = -0.08 + 0.032 * k
    box("Metal", P(x, 1.75, -0.16), (0.012, 0.012, 2.95), (LEAN, 0, 0), bev=0)          # strings
finalize()
