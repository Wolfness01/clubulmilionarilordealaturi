# SM_Toy_Legendary_Submarine: red toy submarine with portholes, periscope and propeller, on a display
# stand (toy #47, Legendary). Red on purpose (not a yellow submarine). Uses Assets/_Shared/toy_lib.py.
# Nose points Blender -Y.
NAME = "SM_Toy_Legendary_Submarine"
COLLECTION = "Toy_Submarine"
SMOOTH = ("Hull",)
COLORS = {
    "Hull":   (210, 40, 40),     # red hull
    "Tower":  (245, 245, 245),   # white conning tower, stripe
    "Glass":  (110, 190, 240),   # portholes
    "Rims":   (195, 200, 210),   # silver porthole rims, periscope
    "Prop":   (240, 190, 50),    # brass propeller
    "Stand":  (70, 72, 80),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

CZ = 1.25
box("Stand", (0, 0, 0.1), (1.2, 2.2, 0.2), bev=0.05)                      # stand base
for y in (-0.6, 0.6):
    box("Stand", (0, y, 0.45), (0.12, 0.12, 0.6), bev=0)                  # posts
    box("Stand", (0, y, 0.72), (0.7, 0.2, 0.08), bev=0.02)                # cradles
blob("Hull", (0, 0, CZ), (0.7, 1.6, 0.6))                                   # hull
box("Tower", (0, 0, CZ), (1.42, 0.25, 1.22), bev=0.05)                      # white belly band ring
box("Tower", (0, -0.1, CZ + 0.75), (0.5, 0.85, 0.5), bev=0.12)             # conning tower
cyl("Rims", (0, -0.25, CZ + 1.25), 0.05, 0.6, segs=8)                       # periscope
box("Rims", (0, -0.36, CZ + 1.52), (0.1, 0.28, 0.1), bev=0.02)
for y in (-0.7, -0.25, 0.4, 0.85):
    for sx in (1, -1):
        cyl("Rims", (0.62 * sx, y, CZ + 0.05), 0.15, 0.06, axis='X', segs=12)
        cyl("Glass", (0.65 * sx, y, CZ + 0.05), 0.11, 0.06, axis='X', segs=12)
for sx in (1, -1):
    box("Hull", (0.65 * sx, -0.95, CZ - 0.05), (0.5, 0.25, 0.06), bev=0.02)  # dive planes
    box("Tower", (0.4 * sx, -0.1, CZ + 0.9), (0.4, 0.2, 0.05), bev=0)       # tower fins
box("Hull", (0, 1.55, CZ + 0.25), (0.06, 0.3, 0.45), bev=0.02)              # rudder
cyl("Rims", (0, 1.65, CZ), 0.06, 0.25, axis='Y', segs=8)                     # prop shaft
for a in (0, 120, 240):
    box("Prop", (0, 1.78, CZ), (0.12, 0.05, 0.45), (0, a, 0), bev=0.01)     # propeller blades
finalize()
