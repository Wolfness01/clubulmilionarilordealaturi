# SM_Toy_Rare_PlushBunny: sitting plush bunny holding a carrot (toy #21, Rare). Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Rare_PlushBunny"
COLLECTION = "Toy_PlushBunny"
SMOOTH = ("Fur", "Pink")
COLORS = {
    "Fur":    (245, 238, 230),  # off-white plush
    "Pink":   (240, 150, 180),  # inner ears, nose, cheeks, foot pads
    "Eyes":   (20, 18, 22),
    "Carrot": (255, 125, 25),
    "Leaves": (70, 175, 60),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

blob("Fur", (0, 0.05, 0.95), (0.9, 0.8, 0.95))                     # body
blob("Fur", (0, -0.05, 2.15), (0.72, 0.65, 0.62))                   # head
blob("Fur", (0, 0.85, 0.5), (0.3, 0.25, 0.28), subdiv=2)            # pompom tail
for sx in (1, -1):
    blob("Fur", (0.3 * sx, 0.05, 3.15), (0.2, 0.13, 0.62), (0, 12 * sx, 0), subdiv=2)   # long ears
    blob("Pink", (0.31 * sx, -0.06, 3.15), (0.11, 0.05, 0.45), (0, 12 * sx, 0), subdiv=2)
    blob("Eyes", (0.25 * sx, -0.62, 2.28), (0.08, 0.05, 0.1), subdiv=2)
    blob("Pink", (0.4 * sx, -0.55, 2.0), (0.12, 0.05, 0.08), subdiv=2)     # cheeks
    blob("Fur", (0.48 * sx, -0.72, 0.25), (0.32, 0.55, 0.25), subdiv=2)    # big feet
    blob("Pink", (0.48 * sx, -1.24, 0.27), (0.2, 0.04, 0.16), subdiv=2)    # foot pads
    blob("Fur", (0.55 * sx, -0.55, 1.15), (0.22, 0.28, 0.42), (25, 0, -25 * sx), subdiv=2)   # arms hugging the carrot
blob("Pink", (0, -0.66, 2.1), (0.08, 0.05, 0.06), subdiv=2)          # nose
blob("Fur", (0, -0.56, 1.95), (0.25, 0.14, 0.15), subdiv=2)          # muzzle
# carrot held across the belly
cyl("Carrot", (0, -0.78, 1.0), 0.17, 1.1, rot=(0, 70, 0), r2=0.04, segs=10)
for k, a in enumerate((-25, 0, 25)):
    box("Leaves", (-0.62, -0.78, 1.25 + 0.04 * k), (0.06, 0.06, 0.35), (0, -20 + a, 0), bev=0)
finalize()
