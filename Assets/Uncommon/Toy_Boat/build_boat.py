# SM_Toy_Uncommon_Boat: toy sailboat (toy #13, Uncommon). Uses Assets/_Shared/toy_lib.py. Bow points Blender -Y.
NAME = "SM_Toy_Uncommon_Boat"
COLLECTION = "Toy_Boat"
COLORS = {
    "Hull":  (40, 120, 200),    # blue hull
    "Deck":  (200, 150, 90),    # light wood deck
    "Stripe": (245, 245, 245),  # white hull stripe
    "Sail":  (248, 246, 238),   # off-white sails
    "Mast":  (110, 70, 35),     # dark wood mast + boom
    "Flag":  (215, 35, 35),     # red flag + cabin roof
    "Cabin": (255, 210, 50),    # yellow cabin
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

# hull: straight body + a pointed bow (box turned 45 degrees), slightly narrower at the waterline
box("Hull", (0, 0.3, 0.42), (1.3, 2.3, 0.7), bev=0.12)
box("Hull", (0, -0.85, 0.42), (0.92, 0.92, 0.7), (0, 0, 45), bev=0.1)
box("Stripe", (0, 0.3, 0.62), (1.32, 2.28, 0.1), bev=0)
box("Stripe", (0, -0.85, 0.62), (0.94, 0.94, 0.1), (0, 0, 45), bev=0)
box("Deck", (0, 0.3, 0.8), (1.18, 2.15, 0.06), bev=0)
box("Deck", (0, -0.85, 0.8), (0.8, 0.8, 0.06), (0, 0, 45), bev=0)
box("Cabin", (0, 0.85, 1.05), (0.8, 0.75, 0.45), bev=0.06)               # cabin
box("Flag", (0, 0.85, 1.32), (0.9, 0.85, 0.08), bev=0.03)                # cabin roof
for x in (-0.41, 0.41):
    box("Hull", (x, 0.85, 1.08), (0.02, 0.18, 0.18), bev=0)              # portholes
cyl("Mast", (0, -0.1, 2.25), 0.07, 2.9, segs=8)                          # mast
box("Mast", (0, 0.45, 1.1), (0.08, 1.15, 0.08), bev=0)                   # boom
prism("Sail", [(-0.03, 1.2), (-0.03, 3.55), (1.0, 1.2)], -0.03, 0.03)     # main sail
prism("Sail", [(-0.17, 1.05), (-0.17, 3.15), (-1.25, 0.95)], -0.03, 0.03) # jib
prism("Flag", [(-0.1, 3.75), (-0.1, 3.5), (0.35, 3.62)], -0.02, 0.02)     # pennant
finalize()
