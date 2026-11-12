# SM_Toy_Secret_MusicBox: ballerina music box, lid open with a mirror, tiny dancer on top (toy #69, Secret).
# Uses Assets/_Shared/toy_lib.py. Front faces Blender -Y.
NAME = "SM_Toy_Secret_MusicBox"
COLLECTION = "Toy_MusicBox"
SMOOTH = ("Tutu", "Skin")
COLORS = {
    "Box":    (245, 150, 190),   # pink box
    "Gold":   (240, 195, 60),    # trim, feet, key, pedestal
    "Velvet": (150, 30, 70),     # inside lining
    "Mirror": (210, 230, 245),   # mirror (Glass/reflective in Studio)
    "Tutu":   (255, 200, 225),   # ballerina tutu
    "Skin":   (238, 192, 160),
    "Hair":   (90, 55, 30),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

W, D, H = 2.4, 1.7, 1.0
for sx in (1, -1):
    for sy in (1, -1):
        blob("Gold", (sx * (W / 2 - 0.2), sy * (D / 2 - 0.2), 0.08), (0.14, 0.14, 0.08), subdiv=1)   # little feet
box("Box", (0, 0, 0.15 + H / 2), (W, D, H), bev=0.1)
box("Gold", (0, 0, 0.17), (W + 0.04, D + 0.04, 0.06), bev=0)
box("Gold", (0, 0, 0.15 + H), (W + 0.04, D + 0.04, 0.06), bev=0)
box("Velvet", (0, 0, 0.15 + H + 0.02), (W - 0.2, D - 0.2, 0.04), bev=0)   # velvet floor
for x in (-0.6, 0.6):
    blob("Gold", (x, -D / 2 - 0.02, 0.65), (0.18, 0.05, 0.18), subdiv=1)   # gold flowers on the front
cyl("Gold", (W / 2 + 0.12, 0, 0.65), 0.05, 0.25, axis='X', segs=8)          # wind-up key
box("Gold", (W / 2 + 0.25, 0, 0.65), (0.06, 0.4, 0.25), bev=0.03)
# lid open upright at the back, mirror inside
box("Box", (0, D / 2 + 0.05, 0.15 + H + 0.78), (W, 0.12, 1.5), (-8, 0, 0), bev=0.06)
box("Velvet", (0, D / 2 - 0.02, 0.15 + H + 0.78), (W - 0.2, 0.02, 1.35), (-8, 0, 0), bev=0)
box("Mirror", (0, D / 2 - 0.04, 0.15 + H + 0.8), (0.9, 0.02, 1.0), (-8, 0, 0), bev=0)
# pedestal + tiny ballerina en pointe
T = 0.15 + H + 0.04
cyl("Gold", (0, -0.2, T + 0.08), 0.25, 0.16, segs=14)
box("Skin", (0.0, -0.2, T + 0.42), (0.06, 0.06, 0.5), bev=0)                # standing leg
box("Skin", (0.12, -0.2, T + 0.6), (0.06, 0.06, 0.4), (0, 70, 0), bev=0)    # raised leg
cyl("Tutu", (0, -0.2, T + 0.72), 0.32, 0.1, segs=14)                        # tutu
box("Tutu", (0, -0.2, T + 0.92), (0.16, 0.12, 0.3), bev=0.04)               # bodice
for sx in (1, -1):
    box("Skin", (0.15 * sx, -0.2, T + 1.17), (0.04, 0.04, 0.32), (0, 25 * sx, 0), bev=0)   # arms up
blob("Skin", (0, -0.2, T + 1.17), (0.09, 0.09, 0.1), subdiv=2)              # head
blob("Hair", (0, -0.18, T + 1.27), (0.07, 0.07, 0.06), subdiv=1)            # bun
finalize()
