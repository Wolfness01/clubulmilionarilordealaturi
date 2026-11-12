# SM_Toy_Mythic_FerrisWheel: toy Ferris wheel with colourful gondolas on an A-frame stand (toy #55, Mythic).
# Uses Assets/_Shared/toy_lib.py. Wheel faces Blender -Y.
NAME = "SM_Toy_Mythic_FerrisWheel"
COLLECTION = "Toy_FerrisWheel"
COLORS = {
    "Frame":   (245, 245, 245),  # white wheel + spokes
    "Stand":   (40, 110, 220),   # blue A-frame + base
    "Hub":     (255, 205, 40),   # yellow hub
    "CarRed":  (225, 45, 50),
    "CarGreen": (60, 185, 80),
    "CarPink": (245, 110, 180),
    "Lights":  (255, 235, 140),  # bulbs on the rim
}
CARS = ["CarRed", "CarGreen", "CarPink"]
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

R, CZ = 1.4, 2.15
box("Stand", (0, 0, 0.1), (2.8, 1.4, 0.2), bev=0.05)                      # base
for sx in (1, -1):
    for sy in (1, -1):
        box("Stand", (0.55 * sx, 0.4 * sy, 1.15), (0.12, 0.12, 2.15), (14 * sy, -14 * sx, 0), bev=0)   # A-frame legs
for sy in (1, -1):
    torus("Frame", (0, 0.2 * sy, CZ), R, 0.05, rot=(90, 0, 0), seg=28, ring=4)   # twin rims
cyl("Hub", (0, 0, CZ), 0.22, 0.6, axis='Y', segs=14)
N = 8
for k in range(N):
    a = 2 * _m.pi * k / N
    x, z = R * _m.cos(a), CZ + R * _m.sin(a)
    for sy in (1, -1):
        box("Frame", (x / 2, 0.2 * sy, (z + CZ) / 2), (R, 0.04, 0.04), (0, -_m.degrees(a), 0), bev=0)   # spokes
    blob("Lights", (x * 1.04, -0.27, CZ + (z - CZ) * 1.04), (0.06, 0.06, 0.06), subdiv=1)
    box("Frame", (x, 0, z), (0.05, 0.45, 0.05), bev=0)                    # gondola axle
    box(CARS[k % 3], (x, 0, z - 0.25), (0.42, 0.36, 0.32), bev=0.06)      # gondola (hangs below the axle)
    box(CARS[k % 3], (x, 0, z - 0.05), (0.46, 0.4, 0.06), bev=0.02)       # gondola roof
finalize()
