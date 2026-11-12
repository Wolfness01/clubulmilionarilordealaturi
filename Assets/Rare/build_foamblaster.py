# SM_Toy_Rare_FoamBlaster: chunky foam-dart blaster standing on its grip (toy #15, Rare). Generic, no brand.
# Uses Assets/_Shared/toy_lib.py. Muzzle points Blender -Y. Bright toy colours.
NAME = "SM_Toy_Rare_FoamBlaster"
COLLECTION = "Toy_FoamBlaster"
SCALE = 0.82     # keeps muzzle-dart to stock inside the 3.7-stud pad
COLORS = {
    "Body":    (40, 110, 220),   # blue
    "Accent":  (255, 140, 20),   # orange
    "Dark":    (40, 40, 48),     # grip, rail, trigger
    "Dart":    (255, 120, 30),   # foam darts
    "DartTip": (25, 45, 140),    # dart tips
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

box("Dark", (0, 0.75, 0.62), (0.5, 0.72, 1.25), (12, 0, 0), bev=0.1)    # grip
box("Body", (0, 0.05, 1.5), (0.62, 2.5, 0.68), bev=0.15)                 # main body
box("Body", (0, 1.35, 1.38), (0.5, 0.6, 0.5), (-10, 0, 0), bev=0.1)     # short stock
cyl("Accent", (0, -0.1, 1.45), 0.48, 0.75, axis='Y', segs=10)            # dart drum
for k in range(5):
    import math as _m
    a = 2 * _m.pi * k / 5
    cyl("Dark", (0.0 + 0.3 * _m.cos(a), -0.1, 1.45 + 0.3 * _m.sin(a)), 0.09, 0.77, axis='Y', segs=8)   # drum holes
cyl("Body", (0, -1.55, 1.55), 0.21, 0.9, axis='Y', segs=12)              # barrel
cyl("Accent", (0, -2.0, 1.55), 0.27, 0.16, axis='Y', segs=12)            # muzzle ring
box("Dark", (0, 0.15, 1.9), (0.24, 1.7, 0.12), bev=0.03)                 # top rail
box("Accent", (0, -0.9, 1.12), (0.68, 0.62, 0.36), bev=0.1)              # pump slide
box("Dark", (0, 0.2, 0.98), (0.14, 0.16, 0.36), (-15, 0, 0), bev=0.04)  # trigger
for sx in (1, -1):
    box("Accent", (0.32 * sx, 0.3, 1.55), (0.03, 1.1, 0.14), bev=0)     # side stripes
# a dart in the muzzle and two spare darts clipped to the stock
cyl("Dart", (0, -2.3, 1.55), 0.12, 0.5, axis='Y', segs=10)
blob("DartTip", (0, -2.58, 1.55), (0.13, 0.1, 0.13), subdiv=2)
for sx in (1, -1):
    cyl("Dart", (0.32 * sx, 1.35, 1.32), 0.1, 0.5, axis='Y', segs=8)
    blob("DartTip", (0.32 * sx, 1.08, 1.32), (0.11, 0.08, 0.11), subdiv=2)
finalize()
