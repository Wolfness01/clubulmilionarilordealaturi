# SM_Toy_Epic_KaraokeMic: toy karaoke microphone standing in its base, with LED ring (toy #29, Epic).
# Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Epic_KaraokeMic"
COLLECTION = "Toy_KaraokeMic"
SMOOTH = ("Grille",)
COLORS = {
    "Handle": (240, 90, 165),    # pink body
    "Grille": (200, 205, 215),   # silver mesh head
    "Ring":   (40, 40, 48),      # dark ring + base
    "LEDs":   (60, 230, 255),    # cyan light-up dots
    "Accent": (255, 215, 50),    # yellow volume buttons
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

cyl("Ring", (0, 0, 0.12), 0.75, 0.24, segs=20)                         # base
cyl("Handle", (0, 0, 0.3), 0.55, 0.14, segs=20, r2=0.45)               # base cup
cyl("Handle", (0, 0, 1.35), 0.26, 2.0, segs=16, r2=0.36)                # handle, wider at the top
cyl("Ring", (0, 0, 2.42), 0.44, 0.18, segs=18)                          # LED ring
for k in range(10):
    a = 2 * _m.pi * k / 10
    blob("LEDs", (0.44 * _m.cos(a), 0.44 * _m.sin(a), 2.42), (0.07, 0.07, 0.07), subdiv=1)
blob("Grille", (0, 0, 2.95), (0.58, 0.58, 0.55), subdiv=3)              # mesh head
for k in range(3):
    torus("Ring", (0, 0, 2.75 + 0.2 * k), 0.57 - 0.07 * k * k, 0.02, seg=16, ring=3)   # mesh bands
for z in (1.5, 1.75):
    box("Accent", (0, -0.31, z), (0.16, 0.06, 0.14), bev=0.02)          # volume buttons
box("Ring", (0, -0.32, 1.2), (0.2, 0.05, 0.08), bev=0)                  # power switch
finalize()
