# SM_Toy_Legendary_GoKart: toy go-kart with big rear tyres and a little checkered flag (toy #41, Legendary).
# Uses Assets/_Shared/toy_lib.py. Front points Blender -Y.
NAME = "SM_Toy_Legendary_GoKart"
COLLECTION = "Toy_GoKart"
COLORS = {
    "Body":   (230, 50, 150),    # magenta bodywork
    "Frame":  (40, 40, 48),      # frame, seat, steering wheel
    "Tyres":  (28, 28, 30),
    "Rims":   (195, 200, 210),
    "White":  (245, 245, 245),   # number plate, flag squares
    "Engine": (140, 145, 155),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

box("Frame", (0, 0, 0.35), (1.3, 3.0, 0.12), bev=0.03)                    # chassis plate
for sx in (1, -1):
    cyl("Tyres", (0.95 * sx, 1.0, 0.45), 0.45, 0.45, axis='X', segs=16)     # big rear tyres
    cyl("Rims", (1.18 * sx, 1.0, 0.45), 0.22, 0.04, axis='X', segs=12)
    cyl("Tyres", (0.85 * sx, -1.05, 0.33), 0.33, 0.35, axis='X', segs=14)   # front tyres
    cyl("Rims", (1.03 * sx, -1.05, 0.33), 0.16, 0.04, axis='X', segs=10)
    box("Body", (0.62 * sx, 0.0, 0.55), (0.2, 1.4, 0.28), bev=0.08)        # side pods
box("Body", (0, -1.35, 0.5), (1.4, 0.4, 0.28), bev=0.1)                   # front nose / bumper
box("White", (0, -1.56, 0.52), (0.6, 0.04, 0.22), bev=0)                  # number plate
box("Body", (0, -0.55, 0.62), (0.9, 0.9, 0.3), (-15, 0, 0), bev=0.1)      # front fairing
box("Frame", (0, 0.45, 0.75), (0.75, 0.7, 0.18), bev=0.06)                # seat base
box("Frame", (0, 0.8, 1.1), (0.75, 0.15, 0.7), (-12, 0, 0), bev=0.06)     # seat back
box("Engine", (0, 1.35, 0.7), (0.6, 0.5, 0.5), bev=0.05)                  # engine
cyl("Frame", (0, -0.25, 0.95), 0.05, 0.6, rot=(-35, 0, 0), segs=8)       # steering column
torus("Frame", (0, -0.42, 1.2), 0.25, 0.04, rot=(-55, 0, 0), seg=14, ring=4)   # steering wheel
box("Body", (0, 1.62, 0.55), (1.6, 0.12, 0.25), bev=0.04)                 # rear bumper
# checkered flag on a pole behind the seat
cyl("Frame", (0.35, 1.0, 1.6), 0.03, 1.9, segs=6)
for i in range(3):
    for j in range(2):
        part = "White" if (i + j) % 2 == 0 else "Frame"
        box(part, (0.35, 1.13 + 0.18 * i, 2.35 + 0.18 * j), (0.03, 0.18, 0.18), bev=0)
finalize()
