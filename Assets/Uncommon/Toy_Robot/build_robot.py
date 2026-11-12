# SM_Toy_Uncommon_Robot: retro wind-up tin robot (toy #9, Uncommon). Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Uncommon_Robot"
COLLECTION = "Toy_Robot"
COLORS = {
    "Metal":  (165, 172, 185),  # silver tin body
    "Trim":   (210, 40, 40),    # red accents
    "Lights": (255, 210, 40),   # eyes, panel lights, antenna bulb
    "Dark":   (40, 40, 48),     # feet, joints, grille
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

for sx in (1, -1):
    box("Dark", (0.45 * sx, -0.08, 0.15), (0.62, 0.85, 0.3), bev=0.06)      # feet
    box("Metal", (0.45 * sx, 0, 0.65), (0.42, 0.42, 0.72), bev=0.06)       # legs
    box("Dark", (0.98 * sx, 0, 2.15), (0.32, 0.32, 0.25), bev=0.04)        # shoulder joints
    box("Metal", (0.98 * sx, 0, 1.6), (0.3, 0.3, 0.95), bev=0.06)          # arms
    box("Trim", (0.98 * sx, -0.05, 1.03), (0.36, 0.42, 0.25), bev=0.05)    # claw hands
    box("Lights", (0.27 * sx, -0.47, 3.0), (0.24, 0.05, 0.2), bev=0)       # eyes
    box("Trim", (0.62 * sx, 0, 2.9), (0.14, 0.3, 0.3), bev=0.03)           # ear bolts
box("Metal", (0, 0, 1.65), (1.5, 1.0, 1.3), bev=0.12)                      # body
box("Trim", (0, -0.52, 1.72), (0.95, 0.06, 0.62), bev=0.02)                # chest panel
for x in (-0.27, 0.0, 0.27):
    box("Lights", (x, -0.56, 1.84), (0.15, 0.04, 0.15), bev=0)             # panel lights
box("Dark", (0, -0.56, 1.55), (0.6, 0.04, 0.12), bev=0)                    # panel slot
box("Dark", (0, 0, 2.4), (0.42, 0.42, 0.22), bev=0.04)                     # neck
box("Metal", (0, 0, 2.9), (1.1, 0.9, 0.8), bev=0.1)                        # head
box("Dark", (0, -0.47, 2.7), (0.6, 0.04, 0.14), bev=0)                     # mouth grille
box("Dark", (0, 0.52, 1.7), (0.12, 0.2, 0.12), bev=0)                      # wind-up key shaft
box("Lights", (0, 0.66, 1.7), (0.55, 0.06, 0.3), bev=0.02)                 # wind-up key
cyl("Dark", (0, 0, 3.55), 0.04, 0.5, segs=8)                               # antenna
blob("Lights", (0, 0, 3.85), (0.14, 0.14, 0.14), subdiv=2)                # antenna bulb
finalize()
