# SM_Toy_Divine_Jukebox: retro arched jukebox with glowing neon tubes and a record window (toy #75, Divine).
# Generic, no brand. Uses Assets/_Shared/toy_lib.py. Front faces Blender -Y.
NAME = "SM_Toy_Divine_Jukebox"
COLLECTION = "Toy_Jukebox"
COLORS = {
    "Wood":    (150, 70, 40),    # cabinet sides
    "Chrome":  (205, 210, 220),  # grille, trim
    "NeonA":   (255, 80, 160),   # pink neon tubes
    "NeonB":   (60, 220, 255),   # cyan neon tubes
    "NeonC":   (255, 200, 50),   # amber arch light
    "Glass":   (40, 30, 70),     # dark record window
    "Record":  (20, 20, 25),     # vinyl
    "Label":   (230, 40, 50),    # record label
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

W, D = 2.3, 1.3
box("Wood", (0, 0, 1.25), (W, D, 2.5), bev=0.12)                            # cabinet
# arched top: half cylinder along Y
cyl("Wood", (0, 0, 2.5), W / 2, D, axis='Y', segs=20)
torus("NeonC", (0, -D / 2 - 0.02, 2.5), W / 2 - 0.08, 0.06, rot=(90, 0, 0), seg=24, ring=4)   # amber arch tube (full ring, lower half hidden)
torus("NeonA", (0, -D / 2 - 0.04, 2.5), W / 2 - 0.3, 0.05, rot=(90, 0, 0), seg=24, ring=4)
for sx in (1, -1):
    box("NeonB", (sx * (W / 2 - 0.15), -D / 2 - 0.03, 1.3), (0.1, 0.06, 2.3), bev=0.02)    # side neon pillars
    box("NeonA", (sx * (W / 2 - 0.32), -D / 2 - 0.03, 1.3), (0.06, 0.06, 2.2), bev=0)
# record window with a vinyl and the arm
box("Chrome", (0, -D / 2 - 0.01, 2.15), (1.4, 0.04, 0.9), bev=0.02)
box("Glass", (0, -D / 2 - 0.03, 2.15), (1.25, 0.03, 0.78), bev=0)
cyl("Record", (0, -D / 2 - 0.06, 2.1), 0.33, 0.03, axis='Y', segs=20)
cyl("Label", (0, -D / 2 - 0.08, 2.1), 0.11, 0.02, axis='Y', segs=12)
box("Chrome", (0.35, -D / 2 - 0.09, 2.3), (0.05, 0.02, 0.4), (0, 35, 0), bev=0)   # tone arm
# song selector buttons
for k in range(6):
    box("NeonC", (-0.5 + 0.2 * k, -D / 2 - 0.03, 1.55), (0.14, 0.04, 0.1), bev=0)
# speaker grille
box("Chrome", (0, -D / 2 - 0.01, 0.8), (1.4, 0.04, 0.95), bev=0.03)
for k in range(6):
    box("Wood", (0, -D / 2 - 0.035, 0.42 + 0.15 * k), (1.3, 0.02, 0.04), bev=0)
box("Chrome", (0, 0, 0.06), (W + 0.06, D + 0.06, 0.12), bev=0.03)            # chrome base
finalize()
