# SM_Toy_Epic_OctopusPlush: happy plush octopus with eight curly tentacles (toy #33, Epic).
# Uses Assets/_Shared/toy_lib.py. Faces Blender -Y.
NAME = "SM_Toy_Epic_OctopusPlush"
COLLECTION = "Toy_OctopusPlush"
SMOOTH = ("Body", "Cheeks")
COLORS = {
    "Body":   (155, 80, 210),    # purple plush
    "Spots":  (200, 150, 240),   # lighter spots
    "Eyes":   (250, 250, 250),
    "Pupils": (20, 18, 24),
    "Cheeks": (245, 130, 175),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

blob("Body", (0, 0, 1.55), (0.95, 0.9, 1.0))                                  # head
blob("Body", (0, 0, 0.75), (0.85, 0.8, 0.45))                                 # skirt where tentacles start
for k in range(8):
    a = 2 * _m.pi * (k + 0.5) / 8
    dx, dy = _m.cos(a), _m.sin(a)
    # tentacle: segments going out along the ground, tip curling up
    pts = [(0.75, 0.45, 0.32, 2), (1.05, 0.28, 0.27, 2), (1.3, 0.2, 0.22, 1), (1.45, 0.32, 0.17, 1), (1.45, 0.52, 0.13, 1)]
    for r, z, s, sub in pts:
        blob("Body", (dx * r, dy * r, z), (s, s, s * 0.9), subdiv=sub)
for (x, y, z, s) in ((0.45, 0.6, 2.1, 0.16), (-0.55, 0.45, 2.25, 0.12), (0.1, 0.85, 1.6, 0.14), (-0.7, -0.2, 2.0, 0.1)):
    blob("Spots", (x, y, z), (s, s, s * 0.5), subdiv=1)
for sx in (1, -1):
    blob("Eyes", (0.33 * sx, -0.78, 1.65), (0.24, 0.12, 0.27), subdiv=2)
    blob("Pupils", (0.33 * sx, -0.88, 1.62), (0.12, 0.06, 0.14), subdiv=2)
    blob("Eyes", (0.36 * sx, -0.93, 1.68), (0.04, 0.02, 0.04), subdiv=1)       # eye shine
    blob("Cheeks", (0.6 * sx, -0.7, 1.35), (0.14, 0.05, 0.09), subdiv=1)
box("Pupils", (0, -0.9, 1.3), (0.22, 0.04, 0.05), bev=0)                       # little smile
finalize()
