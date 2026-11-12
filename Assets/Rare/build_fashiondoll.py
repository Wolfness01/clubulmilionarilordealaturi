# SM_Toy_Rare_FashionDoll: generic fashion doll on a round stand (toy #14, Rare). Original design,
# no brand look (purple dress, dark hair in a bun). Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Rare_FashionDoll"
COLLECTION = "Toy_FashionDoll"
SMOOTH = ("Skin", "Hair")
COLORS = {
    "Skin":  (238, 192, 160),
    "Hair":  (85, 50, 28),      # dark brown
    "Dress": (150, 65, 205),    # purple
    "Shoes": (235, 235, 240),   # white shoes + stand
    "Eyes":  (20, 18, 22),
    "Lips":  (215, 70, 110),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

cyl("Shoes", (0, 0, 0.08), 0.62, 0.16, segs=20)                          # round stand
for sx in (1, -1):
    box("Skin", (0.13 * sx, 0, 0.78), (0.2, 0.2, 1.2), bev=0.05)         # legs
    box("Shoes", (0.13 * sx, -0.05, 0.22), (0.24, 0.34, 0.14), bev=0.04) # shoes
    box("Skin", (0.38 * sx, 0, 2.18), (0.13, 0.13, 0.85), (0, -8 * sx, 0), bev=0.04)   # arms
cyl("Dress", (0, 0, 1.75), 0.62, 0.95, r2=0.27, segs=16)                 # flared skirt
box("Dress", (0, 0, 2.38), (0.5, 0.3, 0.62), bev=0.08)                   # bodice
box("Dress", (0, 0, 2.66), (0.56, 0.32, 0.08), bev=0.02)                 # neckline trim
box("Skin", (0, 0, 2.8), (0.14, 0.14, 0.2), bev=0.03)                    # neck
blob("Skin", (0, 0, 3.12), (0.34, 0.32, 0.4))                            # head
blob("Hair", (0, 0.05, 3.2), (0.38, 0.35, 0.4))                          # hair cap
blob("Hair", (0, 0.12, 3.6), (0.22, 0.22, 0.2), subdiv=2)                # bun
box("Hair", (0, 0.24, 2.85), (0.62, 0.14, 0.75), bev=0.06)               # long hair down the back
blob("Skin", (0, -0.12, 3.07), (0.3, 0.24, 0.32))                        # face (in front of the hair)
for sx in (1, -1):
    blob("Eyes", (0.11 * sx, -0.34, 3.15), (0.045, 0.03, 0.06), subdiv=2)
blob("Lips", (0, -0.34, 2.95), (0.08, 0.03, 0.035), subdiv=2)
finalize()
