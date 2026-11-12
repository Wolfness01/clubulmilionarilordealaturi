# SM_Toy_Special_GingerbreadHouse: cookie house on a snowy board, snow-iced roof, gumdrops, candy-cane door pillars,
# glowing windows (Glow -> Neon in Studio). Special rarity (Santa event). Uses toy_lib.py, faces -Y.
NAME = "SM_Toy_Special_GingerbreadHouse"
COLLECTION = "Toy_GingerbreadHouse"
SMOOTH = ("GumGreen", "GumPink", "GumYellow")
COLORS = {
    "Snow":       (245, 248, 252),
    "Cookie":     (176, 104, 48),
    "CookieDark": (120, 66, 30),
    "Icing":      (255, 255, 255),
    "CandyRed":   (220, 30, 45),
    "Glow":       (255, 205, 110),
    "GumGreen":   (60, 190, 80),
    "GumPink":    (255, 110, 170),
    "GumYellow":  (255, 215, 50),
}
NEON = ("Glow",)
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

box("Snow", (0, 0, 0.1), (3.2, 3.0, 0.2), bev=0.08)                      # snowy board
for x, y, r in ((-1.25, -1.1, 0.22), (1.3, 1.1, 0.25), (-1.3, 1.05, 0.2), (1.25, -1.15, 0.18)):
    blob("Snow", (x, y, 0.2), (r, r, r * 0.6), subdiv=2)
box("Cookie", (0, 0.1, 1.0), (2.3, 1.9, 1.6), bev=0.06)                  # walls (z 0.2..1.8, y -0.85..1.05)
prism("Cookie", [(-0.85, 1.78), (1.05, 1.78), (0.1, 2.55)], -1.13, 1.13)  # gables under the roof
ang = 37.7
for sy, cy, rot in ((-1, -0.45, ang), (1, 0.65, -ang)):
    box("CookieDark", (0, cy, 2.17), (2.6, 1.5, 0.16), rot=(rot, 0, 0), bev=0.04)   # roof slab
    box("Icing", (0, cy + 0.07 * sy, 2.26), (2.5, 1.42, 0.08), rot=(rot, 0, 0), bev=0.03)  # snow on the roof
for k in range(9):                                                        # icing drips on the front eave
    x = -1.2 + 0.3 * k
    blob("Icing", (x, -1.02, 1.68), (0.09, 0.06, 0.13), subdiv=1)
    blob("Icing", (x, 1.22, 1.68), (0.09, 0.06, 0.13), subdiv=1)
box("CookieDark", (0, -0.87, 0.72), (0.6, 0.06, 0.95), bev=0.02)         # door
blob("Icing", (0, -0.9, 1.22), (0.34, 0.04, 0.1), subdiv=1)
blob("GumYellow", (0.18, -0.92, 0.72), (0.05, 0.04, 0.05), subdiv=1)      # door knob
for sx in (1, -1):                                                        # candy-cane pillars
    for i in range(6):
        cyl("CandyRed" if i % 2 == 0 else "Icing", (0.55 * sx, -0.97, 0.28 + 0.19 * i), 0.07, 0.19, segs=8)
    blob("CandyRed", (0.55 * sx, -0.97, 1.42), (0.09, 0.09, 0.09), subdiv=1)
    box("Glow", (0.78 * sx, -0.86, 1.18), (0.4, 0.05, 0.4), bev=0)       # front windows
    box("Icing", (0.78 * sx, -0.89, 1.18), (0.44, 0.03, 0.05), bev=0)
    box("Icing", (0.78 * sx, -0.89, 1.18), (0.05, 0.03, 0.44), bev=0)
    box("Glow", (1.16 * sx, 0.1, 1.1), (0.05, 0.5, 0.42), bev=0)         # side windows
    box("Icing", (1.18 * sx, 0.1, 1.1), (0.03, 0.54, 0.05), bev=0)
box("CookieDark", (0.6, 0.5, 2.7), (0.35, 0.35, 0.6), bev=0.03)          # chimney
box("Icing", (0.6, 0.5, 3.02), (0.45, 0.45, 0.1), bev=0.03)
gums = ("GumGreen", "GumPink", "GumYellow")
for k in range(5):                                                        # gumdrops along the ridge
    blob(gums[k % 3], (-1.0 + 0.5 * k, 0.1, 2.68), (0.13, 0.13, 0.11), subdiv=2)
for k, (x, y) in enumerate(((-1.35, -0.4), (-1.35, 0.4), (1.35, -0.4), (1.35, 0.4), (-0.95, -1.2), (0.95, -1.2))):
    blob(gums[k % 3], (x, y, 0.28), (0.14, 0.14, 0.12), subdiv=2)        # gumdrops around the house
finalize()
