# SM_Toy_Rare_BasketballHoop: mini basketball hoop with net, plus a ball on the base (toy #23, Rare).
# Uses Assets/_Shared/toy_lib.py. Hoop faces Blender -Y.
NAME = "SM_Toy_Rare_BasketballHoop"
COLLECTION = "Toy_BasketballHoop"
SMOOTH = ("Ball",)
COLORS = {
    "Pole":      (40, 40, 48),     # base + pole
    "Board":     (245, 245, 245),  # backboard
    "Lines":     (210, 40, 40),    # red target square + board edge
    "Rim":       (255, 110, 20),   # orange rim
    "Net":       (240, 240, 240),
    "Ball":      (230, 115, 35),   # basketball
    "BallLines": (35, 30, 30),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

box("Pole", (0, 0.2, 0.14), (1.6, 1.9, 0.28), bev=0.06)               # weighted base
cyl("Pole", (0, 0.75, 1.9), 0.08, 3.3, segs=10)                        # pole
box("Pole", (0, 0.65, 3.15), (0.14, 0.3, 0.14), bev=0)                 # arm to the board
box("Board", (0, 0.45, 3.25), (1.7, 0.1, 1.15), bev=0.03)              # backboard
for c, s in (((0, 0.39, 2.98), (0.6, 0.02, 0.05)), ((0, 0.39, 3.36), (0.6, 0.02, 0.05)),
             ((0.28, 0.39, 3.17), (0.05, 0.02, 0.4)), ((-0.28, 0.39, 3.17), (0.05, 0.02, 0.4))):
    box("Lines", c, s, bev=0)                                          # target square
torus("Rim", (0, -0.05, 2.95), 0.36, 0.045, seg=16, ring=4)            # rim
box("Rim", (0, 0.25, 2.95), (0.12, 0.25, 0.06), bev=0)                 # rim bracket
for k in range(8):                                                     # net strings, tapering down
    a = 2 * _m.pi * k / 8
    xt, yt = 0.36 * _m.cos(a), -0.05 + 0.36 * _m.sin(a)
    xb, yb = 0.22 * _m.cos(a), -0.05 + 0.22 * _m.sin(a)
    L = _m.dist((xt, yt, 2.95), (xb, yb, 2.45))
    box("Net", ((xt + xb) / 2, (yt + yb) / 2, 2.7), (0.04, 0.04, L),
        (_m.degrees(_m.atan2(yt - yb, 0.5)), -_m.degrees(_m.atan2(xt - xb, 0.5)), 0), bev=0)
torus("Net", (0, -0.05, 2.47), 0.22, 0.03, seg=12, ring=3)             # net bottom ring
# ball resting on the base
blob("Ball", (0.42, -0.35, 0.28 + 0.38), (0.38, 0.38, 0.38), subdiv=3)
torus("BallLines", (0.42, -0.35, 0.66), 0.385, 0.02, rot=(90, 0, 0), seg=16, ring=3)
torus("BallLines", (0.42, -0.35, 0.66), 0.385, 0.02, rot=(0, 90, 0), seg=16, ring=3)
finalize()
