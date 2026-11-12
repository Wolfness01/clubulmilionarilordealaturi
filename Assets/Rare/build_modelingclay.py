# SM_Toy_Rare_ModelingClay: tub of modeling clay with the lid off, plus clay shapes (toy #17, Rare).
# Generic, no brand. Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Rare_ModelingClay"
COLLECTION = "Toy_ModelingClay"
SMOOTH = ("ClayBlue", "ClayPink", "ClayGreen")
COLORS = {
    "Tub":       (255, 200, 30),   # yellow tub
    "Lid":       (220, 40, 45),    # red lid
    "ClayBlue":  (40, 120, 230),
    "ClayPink":  (245, 110, 170),
    "ClayGreen": (90, 200, 80),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

cyl("Tub", (-0.35, 0.25, 0.8), 0.8, 1.6, segs=20, r2=0.88)               # tub, slightly wider at the top
cyl("Tub", (-0.35, 0.25, 1.62), 0.92, 0.1, segs=20)                       # tub rim
blob("ClayBlue", (-0.35, 0.25, 1.7), (0.78, 0.78, 0.38))                  # clay bulging out of the tub
blob("ClayBlue", (-0.35, 0.25, 2.05), (0.32, 0.32, 0.25), subdiv=2)       # finger-squished top
cyl("Lid", (0.95, 0.55, 0.85), 0.95, 0.14, rot=(0, 72, 0), segs=20)       # lid leaning on the tub
cyl("Lid", (0.88, 0.55, 0.85), 0.82, 0.08, rot=(0, 72, 0), segs=20)       # lid inner lip
# a pink clay snake curling on the pad
import math as _m
for k in range(9):
    a = k * 0.62
    r = 0.35 + 0.06 * k
    blob("ClayPink", (0.55 + r * _m.cos(a), -0.75 + r * _m.sin(a), 0.14), (0.16, 0.16, 0.14), subdiv=2)
blob("ClayPink", (0.55 + 0.83 * _m.cos(8 * 0.62), -0.75 + 0.83 * _m.sin(8 * 0.62), 0.18), (0.2, 0.2, 0.18), subdiv=2)
# a little green clay ball and a flattened pancake
blob("ClayGreen", (-1.05, -0.9, 0.28), (0.3, 0.3, 0.28), subdiv=2)
blob("ClayGreen", (-0.3, -1.05, 0.06), (0.36, 0.3, 0.06), subdiv=2)
finalize()
