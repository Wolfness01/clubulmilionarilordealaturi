# SM_Toy_Uncommon_Dinosaur: chunky toy T-rex (toy #7, Uncommon). Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Uncommon_Dinosaur"
COLLECTION = "Toy_Dinosaur"
SCALE = 0.78     # keeps nose-to-tail inside the 3.7-stud pad
COLORS = {
    "Body":   (230, 95, 30),    # orange
    "Belly":  (255, 215, 120),  # cream-yellow
    "Spikes": (150, 50, 20),    # dark orange-brown
    "Teeth":  (250, 250, 245),
    "Eyes":   (20, 20, 25),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

for sx in (1, -1):
    box("Body", (0.55 * sx, 0.2, 0.95), (0.6, 0.9, 1.0), bev=0.1)          # thighs
    box("Body", (0.55 * sx, 0.3, 0.38), (0.45, 0.5, 0.75), bev=0.08)       # shins
    box("Body", (0.55 * sx, 0.0, 0.11), (0.62, 0.95, 0.22), bev=0.06)      # feet
    for dx in (-0.18, 0.0, 0.18):
        box("Teeth", (0.55 * sx + dx, -0.5, 0.08), (0.1, 0.14, 0.1), bev=0)   # toe claws
    box("Body", (0.62 * sx, -0.62, 1.9), (0.18, 0.45, 0.18), (40, 0, 0), bev=0.04)  # tiny arms
    box("Eyes", (0.57 * sx, -0.95, 3.12), (0.06, 0.2, 0.2), bev=0)        # eyes
box("Body", (0, 0.2, 1.75), (1.4, 1.6, 1.3), (-15, 0, 0), bev=0.15)        # body
box("Belly", (0, -0.6, 1.62), (1.0, 0.14, 1.0), (-15, 0, 0), bev=0.05)     # belly plate
box("Body", (0, 1.2, 1.6), (1.0, 0.9, 0.8), (10, 0, 0), bev=0.12)          # tail
box("Body", (0, 1.9, 1.38), (0.7, 0.8, 0.55), (15, 0, 0), bev=0.1)
box("Body", (0, 2.5, 1.18), (0.4, 0.6, 0.35), (18, 0, 0), bev=0.06)
box("Body", (0, -0.55, 2.45), (0.9, 0.7, 0.8), (-25, 0, 0), bev=0.12)      # neck
box("Body", (0, -1.0, 2.98), (1.1, 1.4, 0.72), bev=0.14)                   # head
box("Body", (0, -1.05, 2.5), (0.95, 1.15, 0.28), (8, 0, 0), bev=0.08)      # lower jaw
for sx in (1, -1):
    for y in (-1.25, -1.45, -1.62):
        box("Teeth", (0.4 * sx, y, 2.6), (0.1, 0.1, 0.14), bev=0)         # teeth
for y, z in ((-0.8, 3.38), (-0.25, 2.95), (0.25, 2.55), (0.85, 2.15), (1.45, 1.95), (2.05, 1.7), (2.6, 1.42)):
    box("Spikes", (0, y, z), (0.16, 0.32, 0.32), (45, 0, 0), bev=0.02)     # back spikes
finalize()
