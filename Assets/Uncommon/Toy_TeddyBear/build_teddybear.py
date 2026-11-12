# SM_Toy_Uncommon_TeddyBear: sitting teddy bear with a red bow (toy #8, Uncommon). Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Uncommon_TeddyBear"
COLLECTION = "Toy_TeddyBear"
SMOOTH = ("Fur", "Muzzle")
COLORS = {
    "Fur":    (160, 100, 55),   # warm brown
    "Muzzle": (228, 190, 145),  # tan: muzzle, belly, ear insides, paw pads
    "Eyes":   (18, 16, 18),     # eyes + nose
    "Bow":    (210, 30, 40),    # red ribbon
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

blob("Fur", (0, 0, 1.05), (1.0, 0.85, 1.1))                         # body
blob("Muzzle", (0, -0.62, 1.0), (0.6, 0.3, 0.65))                   # belly patch
blob("Fur", (0, -0.1, 2.5), (0.82, 0.75, 0.75))                     # head
for sx in (1, -1):
    blob("Fur", (0.58 * sx, 0.0, 3.08), (0.3, 0.17, 0.3), subdiv=2)   # ears
    blob("Muzzle", (0.58 * sx, -0.12, 3.08), (0.18, 0.08, 0.18), subdiv=2)
    blob("Eyes", (0.27 * sx, -0.76, 2.66), (0.09, 0.06, 0.11), subdiv=2)
    blob("Fur", (0.95 * sx, -0.3, 1.35), (0.3, 0.32, 0.62), (20, 0, -20 * sx), subdiv=2)   # arms
    blob("Fur", (0.5 * sx, -0.75, 0.38), (0.38, 0.62, 0.36), subdiv=2)                   # legs sticking out
    blob("Muzzle", (0.5 * sx, -1.33, 0.4), (0.25, 0.05, 0.25), subdiv=2)                 # foot pads
    blob("Bow", (0.26 * sx, -0.7, 1.95), (0.28, 0.12, 0.18), (0, 15 * sx, 0), subdiv=2)  # bow loops
blob("Muzzle", (0, -0.72, 2.35), (0.38, 0.25, 0.28))                # muzzle
blob("Eyes", (0, -0.97, 2.45), (0.14, 0.08, 0.1), subdiv=2)         # nose
blob("Bow", (0, -0.78, 1.95), (0.12, 0.1, 0.12), subdiv=2)          # bow knot
finalize()
