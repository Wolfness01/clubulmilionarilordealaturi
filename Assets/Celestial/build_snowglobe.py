# SM_Toy_Celestial_SnowGlobe: crystal snow globe with a tiny snowy village (cottage + pine tree) inside, on an
# ornate red and gold base (toy #86 "Crystal Snow Globe", Celestial). Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Celestial_SnowGlobe"
COLLECTION = "Toy_SnowGlobe"
SMOOTH = ("Glass", "Snow")
COLORS = {
    "Base":   (175, 30, 40),     # red base
    "Gold":   (240, 190, 60),    # gold trim + star
    "Glass":  (210, 235, 250),   # globe (Glass + transparency in Studio)
    "Snow":   (250, 252, 255),   # snow ground + flakes
    "House":  (190, 120, 70),    # gingerbread-brown cottage
    "Roof":   (150, 40, 45),
    "Tree":   (40, 130, 70),
    "Window": (255, 210, 90),    # warm lit windows (Neon in Studio)
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m, random as _r

rng = _r.Random(86)
cyl("Base", (0, 0, 0.35), 1.15, 0.7, segs=20, r2=0.95)                    # base
torus("Gold", (0, 0, 0.1), 1.12, 0.05, seg=20, ring=3)
torus("Gold", (0, 0, 0.68), 0.95, 0.05, seg=20, ring=3)
for k in range(6):
    a = 2 * _m.pi * k / 6
    blob("Gold", (1.05 * _m.cos(a), 1.05 * _m.sin(a), 0.4), (0.08, 0.08, 0.08), subdiv=1)   # gold studs
CZ = 1.95
blob("Glass", (0, 0, CZ), (1.25, 1.25, 1.25), subdiv=3)                   # glass globe
cyl("Snow", (0, 0, 0.85), 0.95, 0.3, segs=20)                              # snow floor inside
blob("Snow", (0, 0, 0.98), (0.9, 0.9, 0.18), subdiv=2)
# cottage
box("House", (-0.25, 0.1, 1.3), (0.6, 0.5, 0.45), bev=0.03)
for s in (1, -1):
    box("Roof", (-0.25 + 0.16 * s, 0.1, 1.62), (0.42, 0.6, 0.06), (0, 35 * s, 0), bev=0.01)
box("Snow", (-0.25, 0.1, 1.76), (0.15, 0.62, 0.06), bev=0.02)             # snow on the roof ridge
for x in (-0.38, -0.12):
    box("Window", (x, -0.16, 1.32), (0.12, 0.02, 0.12), bev=0)
box("House", (-0.05, 0.15, 1.75), (0.08, 0.08, 0.25), bev=0)               # chimney
# pine tree with a gold star
for k, (z, r) in enumerate(((1.25, 0.32), (1.55, 0.25), (1.82, 0.17))):
    cyl("Tree", (0.45, -0.05, z), r, 0.4, segs=10, r2=0.02)
box("House", (0.45, -0.05, 1.05), (0.08, 0.08, 0.15), bev=0)
blob("Gold", (0.45, -0.05, 2.08), (0.07, 0.07, 0.07), subdiv=1)
# snowflakes floating in the globe
for k in range(14):
    a = rng.uniform(0, 2 * _m.pi); r = rng.uniform(0.1, 0.9); z = rng.uniform(1.6, 2.9)
    lim = _m.sqrt(max(0.0, 1.0 - (z - CZ) ** 2))
    r = min(r, lim)
    blob("Snow", (r * _m.cos(a), r * _m.sin(a), z), (0.04, 0.04, 0.04), subdiv=1)
finalize()
