# SM_Toy_Secret_FireTruck: toy fire truck with ladder, light bar and hose reel (toy #72 "Toy Fire Truck", Secret).
# Uses Assets/_Shared/toy_lib.py. Cab points Blender -Y.
NAME = "SM_Toy_Secret_FireTruck"
COLLECTION = "Toy_FireTruck"
SCALE = 0.96
COLORS = {
    "Red":    (215, 30, 35),
    "White":  (245, 245, 245),   # stripes, ladder rails
    "Chrome": (200, 205, 215),   # bumper, ladder rungs, hose reel
    "Tyres":  (30, 30, 34),
    "Glass":  (110, 190, 240),
    "Lights": (255, 60, 50),     # roof light bar (Neon in Studio)
    "Yellow": (255, 205, 40),    # headlights, hose
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

for sx in (1, -1):
    for y in (-1.05, 0.55, 1.15):
        cyl("Tyres", (0.78 * sx, y, 0.35), 0.35, 0.3, axis='X', segs=16)
        cyl("Chrome", (0.94 * sx, y, 0.35), 0.18, 0.04, axis='X', segs=10)
box("Red", (0, 0.3, 0.75), (1.45, 3.2, 0.5), bev=0.08)                  # chassis/body
box("Red", (0, -1.05, 1.35), (1.45, 0.95, 0.9), bev=0.12)              # cab
box("Glass", (0, -1.53, 1.5), (1.2, 0.04, 0.45), bev=0)                # windscreen
for sx in (1, -1):
    box("Glass", (0.73 * sx, -1.05, 1.5), (0.04, 0.6, 0.38), bev=0)
    box("White", (0.73 * sx, 0.3, 0.75), (0.02, 3.0, 0.1), bev=0)      # side stripes
box("Lights", (0, -1.05, 1.86), (1.0, 0.25, 0.12), bev=0.03)           # light bar
box("Chrome", (0, -1.75, 0.6), (1.4, 0.12, 0.2), bev=0.03)             # bumper
for sx in (1, -1):
    blob("Yellow", (0.5 * sx, -1.58, 1.0), (0.12, 0.05, 0.12), subdiv=1)   # headlights
box("Red", (0, 0.65, 1.25), (1.35, 2.1, 0.5), bev=0.08)                 # equipment body
for k in range(3):
    box("Chrome", (0.69, 0.05 + 0.6 * k, 1.25), (0.02, 0.5, 0.4), bev=0)   # locker doors
cyl("Chrome", (-0.45, 1.45, 1.75), 0.3, 0.4, axis='X', segs=14)         # hose reel
torus("Yellow", (-0.45, 1.45, 1.75), 0.3, 0.06, rot=(0, 90, 0), seg=14, ring=4)
# ladder on top, angled up toward the back
for sx in (1, -1):
    box("White", (0.3 * sx, 0.45, 1.9), (0.08, 2.6, 0.08), (12, 0, 0), bev=0)    # rails rise toward the back, like the rungs
for k in range(10):
    import math as _m
    y = -0.7 + 0.26 * k
    z = 1.9 + (y - 0.45) * _m.tan(_m.radians(12))
    box("Chrome", (0, y, z), (0.6, 0.05, 0.05), bev=0)
box("Red", (0, -0.4, 1.62), (0.4, 0.3, 0.2), bev=0.03)                 # ladder turntable
finalize()
