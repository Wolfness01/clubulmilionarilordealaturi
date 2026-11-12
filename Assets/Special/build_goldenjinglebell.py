# SM_Toy_Special_GoldenJingleBell: big shiny gold Christmas bell on a snowy base, red velvet bow, holly leaves +
# berries, clapper peeking out. Special rarity (Santa event). Uses toy_lib.py, faces -Y.
# Studio: Gold / GoldDark = SmoothPlastic with Reflectance ~0.15.
NAME = "SM_Toy_Special_GoldenJingleBell"
COLLECTION = "Toy_GoldenJingleBell"
SCALE = 1.2
SMOOTH = ("Gold", "GoldDark", "Bow", "Berry")
COLORS = {
    "Gold":     (250, 190, 40),
    "GoldDark": (190, 130, 20),
    "Bow":      (205, 25, 40),
    "Holly":    (35, 130, 55),
    "Berry":    (230, 30, 40),
    "Snow":     (245, 248, 252),
}
NEON = ()
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

cyl("Snow", (0, 0, 0.12), 1.42, 0.24, r2=1.32, segs=20)                    # snowy base
for x, y in ((-1.05, -0.8), (1.1, 0.75), (0.95, -0.95), (-1.0, 0.85)):
    blob("Snow", (x, y, 0.28), (0.24, 0.24, 0.16), subdiv=2)
blob("GoldDark", (0, 0, 0.42), (0.22, 0.22, 0.22), subdiv=2)             # clapper
torus("GoldDark", (0, 0, 0.5), 1.12, 0.13, seg=24, ring=6)               # lip
cyl("Gold", (0, 0, 0.8), 1.15, 0.6, r2=0.84, segs=24)                    # flare
cyl("Gold", (0, 0, 1.6), 0.84, 1.0, r2=0.72, segs=24)                    # body
cyl("Gold", (0, 0, 2.3), 0.72, 0.4, r2=0.36, segs=24)                    # shoulder
blob("Gold", (0, 0, 2.5), (0.37, 0.37, 0.2), subdiv=2)                   # crown
torus("GoldDark", (0, 0, 1.12), 0.86, 0.045, seg=24, ring=4)             # decorative bands
torus("GoldDark", (0, 0, 2.08), 0.75, 0.04, seg=24, ring=4)
torus("Gold", (0, 0, 2.82), 0.2, 0.065, rot=(90, 0, 0), seg=14, ring=5)  # hanging loop
# red velvet bow on the front shoulder
blob("Bow", (0, -0.74, 2.1), (0.15, 0.1, 0.13), subdiv=2)
for sx in (1, -1):
    blob("Bow", (0.32 * sx, -0.7, 2.16), (0.27, 0.09, 0.17), rot=(0, 18 * sx, 0), subdiv=2)
    box("Bow", (0.2 * sx, -0.8, 1.76), (0.13, 0.04, 0.55), rot=(0, 18 * sx, 0), bev=0.02)
# holly: four leaves fanning out on the crown + berries
# leaf outline (y, z) in its own plane, tip along +y, laid flat (rot Y 90) and spun around the bell
leaf = [(0.0, 0.0), (0.12, 0.1), (0.25, 0.07), (0.37, 0.14), (0.5, 0.08), (0.62, 0.0),
        (0.5, -0.08), (0.37, -0.14), (0.25, -0.07), (0.12, -0.1)]
for ang in (-35, 35, 145, 215):
    prism("Holly", leaf, -0.025, 0.025, c=(0, 0, 2.66), rot=(0, 90, ang))
for x, y in ((0.07, -0.1), (-0.09, -0.05), (0.02, 0.09)):
    blob("Berry", (x, y, 2.66), (0.1, 0.1, 0.1), subdiv=2)
finalize()
