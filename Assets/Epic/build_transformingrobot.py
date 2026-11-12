# SM_Toy_Epic_TransformingRobot: robot that turns into a sports car: wheels on the legs, windscreen on the
# chest, car doors on the shoulders (toy #31, Epic). Original orange/grey design (not any famous robot's colours).
# Uses Assets/_Shared/toy_lib.py. Faces Blender -Y.
NAME = "SM_Toy_Epic_TransformingRobot"
COLLECTION = "Toy_TransformingRobot"
COLORS = {
    "Armor":   (240, 120, 25),   # orange car panels
    "Grey":    (150, 155, 165),  # joints, arms
    "Dark":    (40, 40, 48),     # hands, feet, details
    "Windows": (110, 190, 240),  # windscreen chest + door windows
    "Wheels":  (28, 28, 30),
    "Visor":   (60, 230, 255),   # glowing visor
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

for sx in (1, -1):
    box("Dark", (0.42 * sx, -0.08, 0.15), (0.55, 0.85, 0.3), bev=0.05)          # feet
    box("Armor", (0.42 * sx, 0, 0.8), (0.5, 0.55, 1.0), bev=0.06)               # shins
    cyl("Wheels", (0.72 * sx, 0.05, 0.75), 0.32, 0.22, axis='X', segs=14)       # wheels on the calves
    cyl("Grey", (0.84 * sx, 0.05, 0.75), 0.15, 0.04, axis='X', segs=10)        # hubcaps
    box("Grey", (0.42 * sx, 0, 1.55), (0.38, 0.4, 0.55), bev=0.05)              # thighs
    box("Armor", (1.05 * sx, 0, 2.55), (0.5, 0.55, 0.5), bev=0.06)              # shoulders
    box("Armor", (1.0 * sx, 0.25, 3.1), (0.12, 0.7, 0.75), (0, -15 * sx, 0), bev=0.03)   # car doors as wings
    box("Windows", (1.04 * sx, 0.25, 3.25), (0.04, 0.5, 0.3), (0, -15 * sx, 0), bev=0)
    box("Grey", (1.1 * sx, 0, 1.95), (0.3, 0.3, 0.75), bev=0.05)                 # arms
    box("Dark", (1.1 * sx, -0.05, 1.45), (0.34, 0.34, 0.3), bev=0.05)            # fists
box("Grey", (0, 0, 1.95), (0.8, 0.5, 0.3), bev=0.05)                             # waist
box("Armor", (0, 0, 2.55), (1.6, 0.8, 0.95), bev=0.1)                            # chest = car front
box("Windows", (-0.38, -0.41, 2.62), (0.62, 0.04, 0.6), bev=0)                   # windscreen halves
box("Windows", (0.38, -0.41, 2.62), (0.62, 0.04, 0.6), bev=0)
box("Dark", (0, -0.42, 2.18), (1.2, 0.04, 0.12), bev=0)                          # grille
box("Grey", (0, 0, 3.12), (0.28, 0.28, 0.2), bev=0.03)                           # neck
box("Armor", (0, 0, 3.45), (0.62, 0.55, 0.55), bev=0.08)                         # helmet
box("Grey", (0, -0.2, 3.38), (0.45, 0.2, 0.35), bev=0.04)                        # face
box("Visor", (0, -0.31, 3.45), (0.42, 0.03, 0.1), bev=0)                         # visor
for sx in (1, -1):
    box("Armor", (0.3 * sx, 0, 3.8), (0.08, 0.3, 0.25), (0, 12 * sx, 0), bev=0)   # helmet fins
finalize()
