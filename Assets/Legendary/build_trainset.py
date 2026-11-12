# SM_Toy_Legendary_TrainSet: little steam engine and coal car on a round track (toy #43, Legendary).
# Uses Assets/_Shared/toy_lib.py. The train sits on the front of the loop facing +X.
NAME = "SM_Toy_Legendary_TrainSet"
COLLECTION = "Toy_TrainSet"
COLORS = {
    "Rails":  (195, 200, 210),   # silver rails
    "Ties":   (125, 80, 40),     # wooden sleepers
    "Engine": (210, 35, 40),     # red engine
    "Black":  (35, 35, 40),      # boiler front, roof, coal, chimney
    "Gold":   (235, 185, 50),    # brass trim
    "Car":    (40, 110, 220),    # blue coal car
    "Wheels": (60, 62, 70),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

R = 1.5
torus("Rails", (0, 0, 0.12), R - 0.18, 0.04, seg=32, ring=4)
torus("Rails", (0, 0, 0.12), R + 0.18, 0.04, seg=32, ring=4)
for k in range(24):
    a = 2 * _m.pi * k / 24
    box("Ties", (R * _m.cos(a), R * _m.sin(a), 0.05), (0.12, 0.55, 0.08), (0, 0, _m.degrees(a)), bev=0)
# train on the front of the loop (y = -R), running along +X
Y = -R
for x in (-0.95, -0.55, 0.05, 0.45):
    for s in (1, -1):
        cyl("Wheels", (x, Y + 0.2 * s, 0.32), 0.18, 0.08, axis='Y', segs=12)
# engine
box("Engine", (0.25, Y, 0.55), (1.05, 0.5, 0.25), bev=0.04)             # footplate
cyl("Engine", (0.45, Y, 0.85), 0.27, 0.75, axis='X', segs=14)            # boiler
cyl("Black", (0.85, Y, 0.85), 0.28, 0.06, axis='X', segs=14)             # boiler front
torus("Gold", (0.3, Y, 0.85), 0.28, 0.03, rot=(0, 90, 0), seg=14, ring=3)   # brass band
cyl("Black", (0.65, Y, 1.25), 0.09, 0.35, segs=10, r2=0.13)              # chimney
blob("Gold", (0.38, Y, 1.15), (0.1, 0.1, 0.1), subdiv=1)                 # dome
box("Engine", (-0.15, Y, 1.0), (0.45, 0.5, 0.65), bev=0.04)             # cab
box("Black", (-0.15, Y, 1.36), (0.55, 0.6, 0.07), bev=0.02)             # cab roof
box("Gold", (-0.15, Y - 0.255, 1.05), (0.25, 0.02, 0.2), bev=0)          # cab window
box("Gold", (0.95, Y, 0.48), (0.12, 0.5, 0.1), bev=0)                    # buffer beam
# coal car
box("Car", (-0.75, Y, 0.6), (0.65, 0.5, 0.4), bev=0.04)
box("Black", (-0.75, Y, 0.82), (0.55, 0.42, 0.08), bev=0)
for (x, z) in ((-0.85, 0.88), (-0.65, 0.9), (-0.75, 0.94)):
    blob("Black", (x, Y, z), (0.1, 0.1, 0.07), subdiv=1)                # coal lumps
finalize()
