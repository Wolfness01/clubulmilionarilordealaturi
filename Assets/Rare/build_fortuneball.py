# SM_Toy_Rare_FortuneBall: fortune-telling ball on a little stand, with an answer window showing a
# triangle (toy #20, Rare). Generic: deep purple, no number on it. Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Rare_FortuneBall"
COLLECTION = "Toy_FortuneBall"
SMOOTH = ("Ball",)
COLORS = {
    "Ball":     (40, 25, 80),     # deep purple-black
    "Window":   (235, 235, 245),  # white circles (front "8" circle + back window ring)
    "Eight":    (20, 20, 24),     # black 8
    "Liquid":   (20, 40, 110),    # dark blue window liquid
    "Triangle": (90, 170, 255),   # glowing answer triangle
    "Stand":    (190, 145, 60),   # golden-brown stand
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

R = 1.15
CZ = 0.35 + R - 0.12            # ball sits in the stand ring
cyl("Stand", (0, 0, 0.12), 0.85, 0.24, segs=20)                    # base
cyl("Stand", (0, 0, 0.32), 0.62, 0.22, segs=20, r2=0.7)            # cup
blob("Ball", (0, 0, CZ), (R, R, R), subdiv=4)
# Front (facing the player, tilted up): white circle with a black "8" (user's choice, 2026-11-09;
# note: this is close to the Magic 8 Ball trade dress). Back: the answer window with the triangle.
TH = 53.13
def on(d, back=False):
    s = -1 if back else 1
    n = (0, -s * _m.sin(_m.radians(TH)), _m.cos(_m.radians(TH)))
    return (n[0] * d, n[1] * d, CZ + n[2] * d)
# front: the 8
cyl("Window", on(R - 0.02), 0.5, 0.08, rot=(TH, 0, 0), segs=20)
up = (0, _m.cos(_m.radians(TH)), _m.sin(_m.radians(TH)))      # "up" inside the circle's plane
c8 = on(R + 0.04)
for k, (off, rr) in enumerate(((0.12, 0.1), (-0.11, 0.12))):     # top loop smaller, bottom loop bigger
    torus("Eight", (c8[0], c8[1] + up[1] * off, c8[2] + up[2] * off), rr, 0.04, rot=(TH, 0, 0), seg=14, ring=4)
# back: answer window
cyl("Window", on(R - 0.02, back=True), 0.5, 0.08, rot=(-TH, 0, 0), segs=20)
cyl("Liquid", on(R + 0.03, back=True), 0.4, 0.04, rot=(-TH, 0, 0), segs=20)
cyl("Triangle", on(R + 0.06, back=True), 0.27, 0.04, rot=(-TH, 0, 0), segs=3)   # 3 segments = triangle
finalize()
