# SM_Toy_Ancient_ToyUFO: flying saucer with a glass dome and little alien, hovering on a glowing tractor beam
# (toy #96 "Toy UFO", Ancient). Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Ancient_ToyUFO"
COLLECTION = "Toy_ToyUFO"
SMOOTH = ("Hull", "Dome", "Alien", "Beam")
COLORS = {
    "Hull":   (195, 200, 215),   # silver saucer
    "Ring":   (90, 95, 110),     # dark rim band
    "Lights": (90, 255, 160),    # glowing rim lights (Neon)
    "Dome":   (170, 230, 255),   # glass dome (Glass + transparency)
    "Alien":  (120, 220, 90),    # little green alien
    "Eyes":   (20, 20, 25),
    "Beam":   (120, 255, 180),   # tractor beam (Neon + transparency)
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

Z = 2.0
blob("Hull", (0, 0, Z), (1.75, 1.75, 0.38), subdiv=3)                       # saucer
torus("Ring", (0, 0, Z), 1.62, 0.12, seg=28, ring=5)                         # rim band
for k in range(10):
    a = 2 * _m.pi * k / 10
    blob("Lights", (1.72 * _m.cos(a), 1.72 * _m.sin(a), Z), (0.12, 0.12, 0.1), subdiv=1)
cyl("Ring", (0, 0, Z - 0.35), 0.6, 0.15, segs=16)                            # underside engine
cyl("Lights", (0, 0, Z - 0.44), 0.45, 0.04, segs=16)
blob("Dome", (0, 0, Z + 0.35), (0.85, 0.85, 0.7), subdiv=3)                 # glass dome
# alien pilot inside
blob("Alien", (0, 0, Z + 0.4), (0.3, 0.28, 0.25), subdiv=2)                 # body
blob("Alien", (0, -0.02, Z + 0.78), (0.32, 0.3, 0.28), subdiv=2)            # head
for sx in (1, -1):
    blob("Eyes", (0.13 * sx, -0.27, Z + 0.8), (0.1, 0.04, 0.13), (0, 0, 20 * sx), subdiv=1)
    cyl("Alien", (0.15 * sx, 0, Z + 1.12), 0.02, 0.25, rot=(0, 20 * sx, 0), segs=6)   # antennae
    blob("Lights", (0.2 * sx, 0, Z + 1.25), (0.05, 0.05, 0.05), subdiv=1)
# tractor beam down to the pad (holds the saucer up)
cyl("Beam", (0, 0, (Z - 0.45) / 2), 1.1, Z - 0.45, segs=18, r2=0.45)
cyl("Beam", (0, 0, 0.02), 1.15, 0.04, segs=18)
finalize()
