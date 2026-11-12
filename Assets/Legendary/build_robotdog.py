# SM_Toy_Legendary_RobotDog: glossy toy robot puppy with a screen face and antenna tail (toy #44, Legendary).
# Replaced the Toy Shield (2026-11-09). Uses Assets/_Shared/toy_lib.py. Faces Blender -Y.
NAME = "SM_Toy_Legendary_RobotDog"
COLLECTION = "Toy_RobotDog"
COLORS = {
    "Shell":  (235, 238, 245),   # glossy white shell
    "Accent": (40, 140, 230),    # blue ears, back stripe
    "Dark":   (45, 45, 55),      # joints, paws, neck, nose
    "Screen": (25, 30, 40),      # face screen
    "Glow":   (60, 230, 255),    # eyes + tail tip (Neon in Studio)
    "Collar": (215, 40, 45),
    "Tag":    (235, 185, 50),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

# body
box("Shell", (0, 0.25, 1.35), (1.3, 2.0, 1.0), bev=0.28)
box("Accent", (0, 0.3, 1.86), (0.45, 1.55, 0.04), bev=0)                    # back stripe
for sx in (1, -1):
    box("Accent", (0.66 * sx, 0.25, 1.4), (0.03, 1.2, 0.35), bev=0)          # side panels
# legs: dark joint balls + white legs + dark paws
for sx in (1, -1):
    for y in (-0.5, 0.95):
        blob("Dark", (0.5 * sx, y, 0.98), (0.26, 0.26, 0.26), subdiv=2)       # hip / shoulder joints
        box("Shell", (0.5 * sx, y, 0.55), (0.38, 0.4, 0.62), bev=0.1)         # legs
        blob("Dark", (0.5 * sx, y, 0.33), (0.2, 0.2, 0.15), subdiv=1)         # knee
        box("Dark", (0.5 * sx, y - 0.08, 0.11), (0.48, 0.6, 0.22), bev=0.08)  # paws
# neck + collar + tag
cyl("Dark", (0, -0.62, 1.95), 0.28, 0.45, rot=(-25, 0, 0), segs=12)
torus("Collar", (0, -0.65, 1.92), 0.32, 0.07, rot=(-25, 0, 0), seg=14, ring=4)
blob("Tag", (0, -0.98, 1.78), (0.12, 0.05, 0.12), subdiv=1)
# head
box("Shell", (0, -0.9, 2.45), (1.2, 1.05, 0.95), bev=0.28)
box("Screen", (0, -1.43, 2.55), (0.92, 0.04, 0.48), bev=0)                    # face screen
for sx in (1, -1):
    box("Glow", (0.22 * sx, -1.46, 2.58), (0.2, 0.03, 0.22), bev=0)          # eyes
box("Glow", (0, -1.46, 2.4), (0.16, 0.03, 0.04), bev=0)                       # little smile line
box("Shell", (0, -1.55, 2.07), (0.66, 0.5, 0.36), bev=0.12)                   # snout
blob("Dark", (0, -1.81, 2.15), (0.13, 0.06, 0.09), subdiv=1)                  # nose
for sx in (1, -1):
    box("Accent", (0.5 * sx, -0.72, 3.0), (0.14, 0.42, 0.55), (-10, 18 * sx, 0), bev=0.04)   # ear panels
# antenna tail with a glowing tip
cyl("Dark", (0, 1.35, 1.75), 0.05, 0.8, rot=(-35, 0, 0), segs=8)
blob("Glow", (0, 1.6, 2.1), (0.13, 0.13, 0.13), subdiv=2)
finalize()
