# SM_Toy_Legendary_GameController: oversized generic gamepad on a display stand (toy #45, Legendary).
# Original look: no console symbols or letters, plain coloured round buttons. Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Legendary_GameController"
COLLECTION = "Toy_GameController"
SMOOTH = ("Body",)
COLORS = {
    "Body":   (245, 245, 248),   # white shell
    "Dark":   (40, 40, 48),      # sticks, d-pad, triggers, stand
    "Red":    (225, 45, 50),
    "Blue":   (40, 110, 225),
    "Yellow": (255, 205, 40),
    "Green":  (60, 185, 80),
    "Light":  (60, 220, 255),    # glowing light bar
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

RX = -25                                               # rotation about X: negative = top leans back (+Y)
def P(x, z, y=0.0):
    r = _m.radians(RX)
    dz = z - 1.2
    return (x, y * _m.cos(r) - dz * _m.sin(r), 1.2 + y * _m.sin(r) + dz * _m.cos(r))

box("Dark", (0, 0.35, 0.1), (2.2, 1.3, 0.2), bev=0.05)                       # stand base
box("Dark", (0, 0.5, 0.55), (1.0, 0.18, 0.8), (RX, 0, 0), bev=0.04)          # stand back
blob("Body", P(0, 1.35), (1.05, 0.36, 0.55), (RX, 0, 0))                     # centre body
for sx in (1, -1):
    blob("Body", P(0.95 * sx, 1.05), (0.5, 0.38, 0.65), (RX, 0, 15 * sx))    # grips
    box("Dark", P(0.8 * sx, 1.75, 0.15), (0.55, 0.3, 0.14), (RX, 0, 0), bev=0.05)   # triggers
    cyl("Dark", P(0.45 * sx, 1.0, -0.36), 0.16, 0.14, axis='Y', rot=(RX, 0, 0), segs=12)   # sticks
    cyl("Dark", P(0.45 * sx, 1.0, -0.45), 0.2, 0.06, axis='Y', rot=(RX, 0, 0), segs=12)
box("Dark", P(-0.75, 1.42, -0.34), (0.38, 0.1, 0.12), (RX, 0, 0), bev=0)     # d-pad
box("Dark", P(-0.75, 1.42, -0.34), (0.12, 0.1, 0.38), (RX, 0, 0), bev=0)
for part, (dx, dz) in (("Red", (0, 0.17)), ("Blue", (0, -0.17)), ("Yellow", (0.17, 0)), ("Green", (-0.17, 0))):   # own layout
    cyl(part, P(0.75 + dx, 1.42 + dz, -0.35), 0.08, 0.1, axis='Y', rot=(RX, 0, 0), segs=10)   # face buttons
box("Light", P(0, 1.85, -0.05), (0.7, 0.12, 0.06), (RX, 0, 0), bev=0)        # light bar
finalize()
