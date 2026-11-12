# SM_Toy_Rare_Dollhouse: mini dollhouse with a gable roof, windows, door and chimney (toy #25, Rare).
# Uses Assets/_Shared/toy_lib.py. Front door faces Blender -Y.
NAME = "SM_Toy_Rare_Dollhouse"
COLLECTION = "Toy_Dollhouse"
COLORS = {
    "Walls":   (250, 205, 220),  # soft pink
    "Roof":    (175, 55, 65),    # red-brown roof + chimney
    "Trim":    (250, 250, 250),  # white frames, corners
    "Windows": (120, 190, 240),
    "Door":    (130, 80, 45),
    "Flowers": (255, 210, 50),   # flower box blooms
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

W, D, H = 2.8, 2.0, 1.9                       # walls (X, Y, Z)
box("Walls", (0, 0, H / 2), (W, D, H), bev=0.04)
# gable walls front/back: triangle in XZ (prism with rot (0,0,90) maps y -> -x)
for y in (-D / 2 + 0.05, D / 2 - 0.05):
    prism("Walls", [(-W / 2, H), (W / 2, H), (0, H + 1.0)], -0.05, 0.05, c=(0, y, 0), rot=(0, 0, 90))
# roof: two slabs meeting at the ridge (ridge along Y)
import math as _m
pitch = _m.degrees(_m.atan2(1.0, W / 2))
slab = _m.hypot(W / 2, 1.0) + 0.25
for s in (1, -1):
    box("Roof", (s * W / 4 + s * 0.04, 0, H + 0.5 + 0.08), (slab, D + 0.35, 0.14), (0, s * pitch, 0), bev=0.03)
box("Roof", (0.75, 0.3, H + 0.9), (0.35, 0.35, 0.9), bev=0.03)        # chimney
box("Trim", (0.75, 0.3, H + 1.37), (0.45, 0.45, 0.08), bev=0)          # chimney cap
# front: door + two windows with frames + flower box; side windows
box("Door", (0, -D / 2 - 0.01, 0.55), (0.5, 0.04, 0.95), bev=0)
box("Trim", (0, -D / 2 - 0.005, 0.57), (0.62, 0.03, 1.05), bev=0)
for x in (-0.85, 0.85):
    box("Trim", (x, -D / 2 - 0.005, 1.25), (0.62, 0.03, 0.62), bev=0)
    box("Windows", (x, -D / 2 - 0.015, 1.25), (0.5, 0.03, 0.5), bev=0)
    box("Trim", (x, -D / 2 - 0.02, 1.25), (0.5, 0.02, 0.05), bev=0)   # window cross bar
    box("Roof", (x, -D / 2 - 0.1, 0.88), (0.6, 0.18, 0.14), bev=0.02)  # flower box
    for dx in (-0.18, 0, 0.18):
        blob("Flowers", (x + dx, -D / 2 - 0.12, 1.0), (0.08, 0.08, 0.08), subdiv=1)
box("Windows", (0, -D / 2 - 0.015, 2.35), (0.4, 0.03, 0.4), bev=0)     # attic window
for sx in (1, -1):
    box("Windows", (sx * (W / 2 + 0.01), 0, 1.2), (0.03, 0.6, 0.6), bev=0)
    for sy in (1, -1):
        box("Trim", (sx * W / 2, sy * D / 2, H / 2), (0.1, 0.1, H), bev=0)   # corner trims
finalize()
