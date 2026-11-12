# SM_Toy_Ancient_HoloCard: giant holographic trading card in a clear display case on a stand
# (toy #94 "Holo Trading Card", Ancient). Original card design (silver/purple frame, dragon-star art, no game logo).
# Uses Assets/_Shared/toy_lib.py. Card faces Blender -Y.
NAME = "SM_Toy_Ancient_HoloCard"
COLLECTION = "Toy_HoloCard"
COLORS = {
    "Frame":  (200, 205, 220),   # silver card border
    "Inner":  (120, 60, 200),    # purple inner border
    "HoloA":  (255, 90, 200),    # holographic rainbow stripes (Neon in Studio)
    "HoloB":  (90, 220, 255),
    "HoloC":  (255, 230, 90),
    "Art":    (40, 30, 70),      # art window background
    "Star":   (255, 225, 90),    # star art
    "Case":   (210, 235, 250),   # clear acrylic case (Glass + transparency)
    "Stand":  (45, 45, 55),
}
HOLO = ["HoloA", "HoloB", "HoloC"]
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

W, H, Z0 = 2.2, 3.1, 0.45                       # card size, bottom edge height
TILT = -8                                       # leaning back a little (rotation about X)
def P(x, z, y=0.0):
    r = _m.radians(TILT)
    dz = z - Z0
    return (x, y * _m.cos(r) - dz * _m.sin(r), Z0 + y * _m.sin(r) + dz * _m.cos(r))
def B(part, x, z, s, y=0.0):
    box(part, P(x, z, y), s, (TILT, 0, 0), bev=0)

box("Stand", (0, 0.1, 0.12), (2.6, 1.0, 0.24), bev=0.06)                     # stand
box("Stand", (0, 0.1, 0.33), (2.5, 0.35, 0.2), bev=0.03)                     # slot block
B("Case", 0, Z0 + H / 2, (W + 0.2, 0.22, H + 0.2))                           # acrylic case
B("Frame", 0, Z0 + H / 2, (W, 0.05, H), y=-0.12)                             # card
B("Inner", 0, Z0 + H / 2, (W - 0.2, 0.02, H - 0.2), y=-0.15)
B("Art", 0, Z0 + H * 0.6, (W - 0.45, 0.02, H * 0.45), y=-0.165)              # art window
for k in range(7):                                                           # diagonal holo stripes across the art
    B(HOLO[k % 3], -0.75 + 0.25 * k, Z0 + H * 0.6, (0.08, 0.01, H * 0.42), y=-0.18)
# star art (five-point star) in the window
star = []
for k in range(10):
    a = _m.pi / 2 + k * _m.pi / 5
    r = 0.5 if k % 2 == 0 else 0.2
    star.append((r * _m.cos(a), r * _m.sin(a)))
cx, cy, cz = P(0, Z0 + H * 0.6, -0.2)
prism("Star", [(-x, z + cz) for x, z in star], cy - 0.015, cy + 0.015, c=(cx, 0, 0), rot=(0, 0, 90))
# name bar + stat lines
B("HoloC", 0, Z0 + H - 0.3, (W - 0.45, 0.02, 0.18), y=-0.17)
for k in range(3):
    B("Frame", -0.15, Z0 + 0.65 + 0.2 * k, (W - 0.8, 0.02, 0.06), y=-0.17)
    B(HOLO[k], 0.75, Z0 + 0.65 + 0.2 * k, (0.15, 0.02, 0.12), y=-0.17)
finalize()
