# SM_Toy_Rare_FidgetSpinner: three-lobe fidget spinner standing upright on a display stand (toy #24, Rare).
# Uses Assets/_Shared/toy_lib.py. Spinner face points Blender -Y.
NAME = "SM_Toy_Rare_FidgetSpinner"
COLLECTION = "Toy_FidgetSpinner"
COLORS = {
    "Body":  (28, 28, 34),      # black body
    "Rings": (190, 195, 205),   # silver bearings
    "Caps":  (0, 200, 220),     # cyan caps
    "Stand": (70, 72, 80),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

CZ = 1.55                     # spinner centre height
ARM = 0.88                    # centre-to-lobe distance
T = 0.36                      # thickness
lobes = [(ARM * _m.cos(_m.radians(a)), CZ + ARM * _m.sin(_m.radians(a))) for a in (90, 210, 330)]
cyl("Body", (0, 0, CZ), 0.55, T, axis='Y', segs=20)                    # centre hub
for (x, z) in lobes:
    cyl("Body", (x, 0, z), 0.55, T, axis='Y', segs=20)                 # lobes
    ang = _m.degrees(_m.atan2(x, z - CZ))
    box("Body", (x / 2, 0, (z + CZ) / 2), (0.55, T, ARM), (0, ang, 0), bev=0)   # arms joining hub and lobe
for (x, z) in [(0, CZ)] + lobes:
    cyl("Rings", (x, 0, z), 0.42, T + 0.06, axis='Y', segs=18)         # bearings
    cyl("Caps", (x, 0, z), 0.27, T + 0.14, axis='Y', segs=16)          # caps
cyl("Stand", (0, 0.45, 0.09), 0.6, 0.18, segs=18)                      # base
box("Stand", (0, 0.45, (CZ + 0.18) / 2), (0.14, 0.14, CZ - 0.05), bev=0)   # post up to the hub
box("Stand", (0, 0.27, CZ), (0.12, 0.36, 0.12), bev=0)                 # peg into the hub
finalize()
