# SM_Toy_Secret_RCExcavator: RC toy excavator on tracks with the boom raised (toy #70, Secret).
# Uses Assets/_Shared/toy_lib.py. Bucket points Blender -Y. Yellow: give it a GoldColor override in Studio.
NAME = "SM_Toy_Secret_RCExcavator"
COLLECTION = "Toy_RCExcavator"
COLORS = {
    "Yellow": (255, 190, 25),    # construction yellow
    "Black":  (40, 40, 45),      # tracks, stripes
    "Metal":  (150, 155, 165),   # hydraulic rams, bucket teeth, wheels
    "Glass":  (110, 190, 240),
    "Light":  (255, 120, 30),    # orange beacon
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

for sx in (1, -1):
    box("Black", (0.8 * sx, 0.3, 0.32), (0.5, 2.5, 0.6), bev=0.2)            # tracks
    for k in range(4):
        cyl("Metal", (1.06 * sx, -0.5 + 0.55 * k, 0.32), 0.17, 0.04, axis='X', segs=10)
box("Black", (0, 0.3, 0.55), (1.1, 1.6, 0.25), bev=0.04)                     # undercarriage
cyl("Black", (0, 0.35, 0.72), 0.6, 0.12, segs=16)                             # slew ring
box("Yellow", (0, 0.55, 1.1), (1.6, 1.9, 0.6), bev=0.1)                       # upper body
box("Yellow", (-0.35, 0.05, 1.75), (0.85, 0.85, 0.85), bev=0.1)              # cab
box("Glass", (-0.35, -0.38, 1.8), (0.7, 0.04, 0.6), bev=0)
box("Glass", (-0.78, 0.05, 1.8), (0.04, 0.7, 0.6), bev=0)
for k in range(3):
    box("Black", (0, 1.2, 0.95 + 0.15 * k), (1.62, 0.6, 0.05), bev=0)        # engine grille stripes
cyl("Light", (-0.35, 0.05, 2.25), 0.1, 0.15, segs=10)                         # beacon
# boom up and forward, arm angled down, bucket
def arm_seg(p, q, w):
    L = _m.dist(p, q)
    mid = tuple((p[i] + q[i]) / 2 for i in range(3))
    pitch = _m.degrees(_m.atan2(q[2] - p[2], q[1] - p[1]))
    box("Yellow", mid, (w, L, w), (pitch, 0, 0), bev=0.06)
P0, P1, P2 = (0.35, 0.2, 1.3), (0.35, -0.9, 2.8), (0.35, -1.6, 1.7)
arm_seg(P0, P1, 0.3)
arm_seg(P1, P2, 0.24)
cyl("Metal", (0.35, -0.2, 1.75), 0.06, 1.0, rot=(-35, 0, 0), segs=8)          # boom ram
box("Yellow", (0.35, -1.75, 1.35), (0.65, 0.5, 0.5), (25, 0, 0), bev=0.06)    # bucket
for x in (0.17, 0.35, 0.53):
    box("Metal", (x, -1.95, 1.08), (0.08, 0.15, 0.12), (25, 0, 0), bev=0)     # bucket teeth
finalize()
