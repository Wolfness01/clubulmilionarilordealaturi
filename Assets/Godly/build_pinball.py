# SM_Toy_Godly_Pinball: mini pinball machine with a glowing backbox, bumpers and flippers (toy #63, Godly).
# Generic, no licensed theme. Uses Assets/_Shared/toy_lib.py. Player end faces Blender -Y.
NAME = "SM_Toy_Godly_Pinball"
COLLECTION = "Toy_Pinball"
SCALE = 0.95
COLORS = {
    "Cabinet": (40, 80, 200),    # blue cabinet + backbox
    "Stars":   (255, 210, 45),   # yellow stars, trim
    "Legs":    (190, 195, 205),  # silver legs + rails
    "Field":   (25, 20, 45),     # dark playfield
    "Bumpers": (240, 60, 140),   # pink bumpers
    "Flipper": (250, 250, 250),
    "Display": (60, 230, 255),   # glowing backbox screen
    "Glass":   (200, 230, 250),  # glass top (Glass + transparency in Studio)
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

SLOPE = 6                                                        # playfield rises toward the back
for sx in (1, -1):
    for y in (-1.3, 1.1):
        box("Legs", (0.7 * sx, y, 0.6 + (0.1 if y > 0 else 0)), (0.12, 0.12, 1.2 + (0.2 if y > 0 else 0)), bev=0)   # legs
box("Cabinet", (0, -0.1, 1.45), (1.6, 3.0, 0.55), (SLOPE, 0, 0), bev=0.08)        # cabinet
box("Field", (0, -0.1, 1.73), (1.4, 2.8, 0.04), (SLOPE, 0, 0), bev=0)             # playfield
box("Glass", (0, -0.1, 1.8), (1.42, 2.82, 0.03), (SLOPE, 0, 0), bev=0)            # glass
for sx in (1, -1):
    box("Legs", (0.78 * sx, -0.1, 1.76), (0.06, 3.0, 0.08), (SLOPE, 0, 0), bev=0)  # side rails
def F(y):
    return 1.75 + y * _m.sin(_m.radians(SLOPE))                                  # field height at y
for (x, y) in ((-0.35, 0.6), (0.35, 0.6), (0.0, 0.2)):
    cyl("Bumpers", (x, y, F(y) + 0.1), 0.17, 0.2, segs=12)                        # pop bumpers
    cyl("Stars", (x, y, F(y) + 0.21), 0.12, 0.03, segs=12)
for sx in (1, -1):
    box("Flipper", (0.28 * sx, -1.15, F(-1.15) + 0.05), (0.42, 0.1, 0.08), (0, 0, -20 * sx), bev=0.02)   # flippers
    box("Bumpers", (0.55 * sx, -0.6, F(-0.6) + 0.08), (0.08, 0.6, 0.14), (0, 0, 15 * sx), bev=0)        # slingshots
blob("Legs", (0.1, -0.4, F(-0.4) + 0.1), (0.08, 0.08, 0.08), subdiv=2)            # steel ball
# backbox
box("Cabinet", (0, 1.45, 2.55), (1.6, 0.35, 1.3), bev=0.08)
box("Display", (0, 1.27, 2.6), (1.3, 0.03, 0.9), bev=0)
for (x, z) in ((-0.4, 2.75), (0.35, 2.45), (0.0, 2.85)):
    box("Stars", (x, 1.25, z), (0.18, 0.02, 0.18), (0, 45, 0), bev=0)             # star decals on the screen
box("Stars", (0, 1.45, 3.22), (1.62, 0.37, 0.06), bev=0)                          # trim
for x in (-0.3, 0.3):
    cyl("Stars", (x, -1.6, 1.45), 0.08, 0.06, axis='Y', segs=10)                  # flipper buttons / plunger
finalize()
