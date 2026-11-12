# SM_Toy_Legendary_UnicornPlush: sitting plush unicorn with a flowing pastel mane and golden horn
# (toy #38, Legendary). Uses Assets/_Shared/toy_lib.py. Faces Blender -Y.
NAME = "SM_Toy_Legendary_UnicornPlush"
COLLECTION = "Toy_UnicornPlush"
SMOOTH = ("Fur", "ManePink", "ManePurple", "ManeBlue", "Hooves")
COLORS = {
    "Fur":        (248, 244, 250),
    "ManePink":   (245, 130, 190),
    "ManePurple": (170, 120, 230),
    "ManeBlue":   (120, 190, 245),
    "Horn":       (255, 210, 80),
    "Hooves":     (190, 160, 230),
    "Eyes":       (22, 20, 26),
    "Cheeks":     (245, 160, 190),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

MANE = ["ManePink", "ManePurple", "ManeBlue"]
blob("Fur", (0, 0.2, 0.95), (0.8, 1.0, 0.85))                           # body
blob("Fur", (0, -0.35, 1.85), (0.42, 0.45, 0.55), (-20, 0, 0), subdiv=2) # neck
blob("Fur", (0, -0.5, 2.35), (0.55, 0.55, 0.52))                         # head
blob("Fur", (0, -0.95, 2.18), (0.3, 0.38, 0.27), subdiv=2)               # slim muzzle (same white fur)
for sx in (1, -1):
    blob("Cheeks", (0.11 * sx, -1.3, 2.22), (0.05, 0.03, 0.04), subdiv=1)   # nostrils
    blob("Eyes", (0.27 * sx, -0.93, 2.47), (0.09, 0.05, 0.13), subdiv=2)    # big eyes
    blob("Fur", (0.3 * sx, -0.97, 2.52), (0.03, 0.02, 0.03), subdiv=1)      # eye shine
    blob("Cheeks", (0.4 * sx, -0.85, 2.22), (0.1, 0.04, 0.07), subdiv=1)
    blob("Fur", (0.3 * sx, -0.35, 2.85), (0.11, 0.07, 0.22), (0, 15 * sx, 0), subdiv=2)   # ears
    blob("Fur", (0.38 * sx, -0.6, 0.5), (0.18, 0.18, 0.48), subdiv=2)     # front legs
    blob("Hooves", (0.38 * sx, -0.64, 0.09), (0.19, 0.19, 0.09), subdiv=1)
    blob("Fur", (0.58 * sx, 0.25, 0.38), (0.26, 0.55, 0.32), subdiv=2)    # hind legs tucked
    blob("Hooves", (0.58 * sx, -0.27, 0.22), (0.17, 0.07, 0.17), subdiv=1)
cyl("Horn", (0, -0.7, 3.05), 0.13, 0.7, rot=(-18, 0, 0), r2=0.02, segs=10)   # horn
for k in range(3):
    torus("Horn", (0, -0.66 + 0.06 * k, 2.85 + 0.18 * k), 0.12 - 0.03 * k, 0.022, rot=(-18, 0, 0), seg=10, ring=3)
# big flowing mane: forelock + a cascade down the back of the head and neck
blob(MANE[0], (0, -0.75, 2.85), (0.22, 0.2, 0.15), subdiv=2)              # forelock
for k, (y, z, s) in enumerate(((-0.45, 2.95, 0.3), (-0.15, 2.85, 0.34), (0.1, 2.6, 0.34), (0.25, 2.3, 0.32),
                                (0.32, 2.0, 0.3), (0.35, 1.72, 0.26))):
    blob(MANE[k % 3], (0.08, y, z), (s * 0.9, s, s), subdiv=2)
    blob(MANE[(k + 1) % 3], (-0.12, y + 0.05, z - 0.08), (s * 0.7, s * 0.8, s * 0.8), subdiv=1)
# tail
for k, (y, z) in enumerate(((1.12, 0.95), (1.35, 0.72), (1.45, 0.45), (1.42, 0.22))):
    blob(MANE[(k + 1) % 3], (0, y, z), (0.24, 0.22, 0.26), subdiv=2)
finalize()
