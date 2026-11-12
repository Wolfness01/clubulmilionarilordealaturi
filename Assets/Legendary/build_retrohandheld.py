# SM_Toy_Legendary_RetroHandheld: original landscape-style retro handheld console on a stand (toy #42, Legendary).
# Deliberately not a famous console's look: cherry red, wide landscape body, round yellow buttons.
# Uses Assets/_Shared/toy_lib.py. Screen faces Blender -Y.
NAME = "SM_Toy_Legendary_RetroHandheld"
COLLECTION = "Toy_RetroHandheld"
COLORS = {
    "Body":    (215, 45, 60),    # cherry red
    "Bezel":   (35, 35, 42),     # screen bezel, d-pad
    "Screen":  (90, 210, 175),   # glowing screen
    "Pixels":  (25, 80, 70),     # little game on the screen
    "Buttons": (255, 210, 45),   # yellow round buttons
    "Grey":    (150, 155, 165),  # start/select, speaker
    "Stand":   (60, 62, 70),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

RX = -15                                               # rotation about X: negative = top leans back (+Y)
import math as _m
def P(x, z, y=0.0):
    """Upright-console point (x, y, z) -> world, rotated about the pivot line z = 1.3."""
    r = _m.radians(RX)
    dz = z - 1.3
    return (x, y * _m.cos(r) - dz * _m.sin(r), 1.3 + y * _m.sin(r) + dz * _m.cos(r))
def B(part, x, z, s, y=0.0, bev=0.03):
    box(part, P(x, z, y), s, (RX, 0, 0), bev=bev)
def Cy(part, x, z, r, d, y=0.0, segs=12):
    cyl(part, P(x, z, y), r, d, axis='Y', rot=(RX, 0, 0), segs=segs)

box("Stand", (0, 0.45, 0.1), (2.2, 1.3, 0.2), bev=0.05)                  # stand base
box("Stand", (0, 0.55, 0.55), (1.8, 0.2, 0.9), (RX, 0, 0), bev=0.04)     # stand back
B("Body", 0, 1.3, (3.0, 0.4, 1.7), bev=0.25)                             # console body (landscape)
B("Bezel", 0, 1.38, (1.45, 0.05, 1.15), y=-0.21)                         # bezel
B("Screen", 0, 1.38, (1.2, 0.04, 0.92), y=-0.23)                         # screen
for (x, z) in ((-0.3, 1.2), (-0.15, 1.2), (0.0, 1.35), (0.15, 1.2), (0.3, 1.5), (0.0, 1.55)):
    B("Pixels", x, z, (0.12, 0.02, 0.12), y=-0.25, bev=0)                 # tiny platformer scene
B("Bezel", -1.1, 1.3, (0.42, 0.06, 0.14), y=-0.21, bev=0)                # d-pad
B("Bezel", -1.1, 1.3, (0.14, 0.06, 0.42), y=-0.21, bev=0)
Cy("Buttons", 1.0, 1.45, 0.13, 0.08, y=-0.22)                             # round buttons
Cy("Buttons", 1.25, 1.2, 0.13, 0.08, y=-0.22)
for x in (-0.18, 0.18):
    B("Grey", x, 0.62, (0.25, 0.05, 0.07), y=-0.21, bev=0)                # start / select
for k in range(4):
    B("Grey", 1.1, 0.75 + 0.07 * k, (0.35, 0.04, 0.03), y=-0.21, bev=0)   # speaker slots
finalize()
