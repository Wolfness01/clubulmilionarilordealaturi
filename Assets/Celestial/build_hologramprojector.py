# SM_Toy_Celestial_HologramProjector: sci-fi projector base beaming up a glowing hologram planet with a ring
# (toy #83, Celestial). Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Celestial_HologramProjector"
COLLECTION = "Toy_HologramProjector"
SMOOTH = ("Holo", "Beam")
COLORS = {
    "Base":   (45, 48, 60),      # dark tech base
    "Trim":   (190, 195, 205),   # silver trim
    "Lights": (60, 230, 255),    # glowing ring lights (Neon)
    "Lens":   (150, 240, 255),   # emitter lens (Neon)
    "Beam":   (90, 210, 255),    # light cone (Neon + transparency)
    "Holo":   (80, 200, 255),    # hologram planet (Neon + transparency)
    "HoloRing": (255, 90, 200),  # hologram ring (Neon + transparency)
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

cyl("Base", (0, 0, 0.2), 1.2, 0.4, segs=8, r2=1.05)                     # octagonal base
cyl("Trim", (0, 0, 0.42), 1.06, 0.06, segs=8)
torus("Lights", (0, 0, 0.47), 0.85, 0.05, seg=24, ring=4)                # glowing ring
for k in range(8):
    a = 2 * _m.pi * (k + 0.5) / 8
    box("Lights", (1.1 * _m.cos(a), 1.1 * _m.sin(a), 0.2), (0.25, 0.04, 0.1), (0, 0, _m.degrees(a) + 90), bev=0)   # side lights
cyl("Base", (0, 0, 0.6), 0.45, 0.3, segs=16, r2=0.35)                    # emitter housing
cyl("Lens", (0, 0, 0.77), 0.3, 0.05, segs=16)
cyl("Beam", (0, 0, 1.4), 0.3, 1.2, segs=16, r2=0.9)                       # light cone widening upward
blob("Holo", (0, 0, 2.6), (0.75, 0.75, 0.75), subdiv=3)                   # hologram planet
for (x, y, z) in ((0.3, -0.5, 2.9), (-0.45, -0.4, 2.4), (0.1, -0.7, 2.4)):
    blob("Lens", (x, y, z), (0.18, 0.1, 0.12), subdiv=1)                  # continents
torus("HoloRing", (0, 0, 2.6), 1.15, 0.05, rot=(20, 0, 0), seg=28, ring=4)    # planet ring
for (x, y, z) in ((1.1, 0.2, 3.3), (-1.0, -0.3, 3.1), (0.8, -0.6, 1.9), (-0.9, 0.4, 2.0)):
    blob("HoloRing", (x, y, z), (0.07, 0.07, 0.07), subdiv=1)             # floating holo sparks
finalize()
