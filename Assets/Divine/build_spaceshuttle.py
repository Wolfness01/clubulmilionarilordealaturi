# SM_Toy_Divine_SpaceShuttle: toy space shuttle standing on its launch pad with fuel tank, boosters and
# glowing exhaust (toy #76, Divine). No agency logos. Uses Assets/_Shared/toy_lib.py. Orbiter faces Blender -Y.
NAME = "SM_Toy_Divine_SpaceShuttle"
COLLECTION = "Toy_SpaceShuttle"
SCALE = 0.97
SMOOTH = ("Tank", "Boosters", "Flames")
COLORS = {
    "White":    (245, 245, 248),  # orbiter
    "Black":    (35, 35, 40),     # nose, belly, wing edges
    "Tank":     (225, 120, 40),   # orange fuel tank
    "Boosters": (235, 235, 240),
    "Pad":      (80, 82, 90),     # launch pad
    "Flames":   (255, 150, 40),   # exhaust (Neon in Studio)
    "Window":   (40, 60, 90),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

box("Pad", (0, 0.2, 0.15), (2.6, 2.4, 0.3), bev=0.06)                      # launch pad
cyl("Flames", (0, 0.3, 0.5), 0.15, 0.45, segs=12, r2=0.45)                 # exhaust glow at the base
for sx in (1, -1):
    cyl("Flames", (0.48 * sx, 0.35, 0.5), 0.1, 0.4, segs=10, r2=0.25)
Z0 = 0.75
# external tank (centre, behind the orbiter) + boosters
cyl("Tank", (0, 0.35, Z0 + 1.35), 0.42, 2.7, segs=16)
cyl("Tank", (0, 0.35, Z0 + 3.0), 0.42, 0.6, segs=16, r2=0.04)
for sx in (1, -1):
    cyl("Boosters", (0.6 * sx, 0.35, Z0 + 1.25), 0.17, 2.5, segs=12)
    cyl("Boosters", (0.6 * sx, 0.35, Z0 + 2.65), 0.17, 0.3, segs=12, r2=0.02)
    cyl("Black", (0.6 * sx, 0.35, Z0 + 0.05), 0.2, 0.15, segs=12, r2=0.15)
# orbiter strapped to the front of the tank, nose up
box("White", (0, -0.22, Z0 + 1.15), (0.5, 0.5, 2.0), bev=0.15)
cyl("White", (0, -0.22, Z0 + 2.35), 0.26, 0.45, segs=12, r2=0.06)
cyl("Black", (0, -0.22, Z0 + 2.62), 0.07, 0.12, segs=10, r2=0.01)          # nose tip
box("Black", (0, -0.03, Z0 + 1.15), (0.48, 0.04, 1.9), bev=0)              # dark belly against the tank
box("Window", (0, -0.47, Z0 + 2.05), (0.3, 0.03, 0.12), bev=0)             # cockpit windows
# delta wings (flat triangles out to both sides, in the orbiter's plane)
prism("White", [(0.0, Z0 + 0.1), (0.0, Z0 + 1.2), (0.85, Z0 + 0.1)], -0.24, -0.18, rot=(0, 0, 90))    # -> left (-X)
prism("White", [(0.0, Z0 + 0.1), (0.0, Z0 + 1.2), (0.85, Z0 + 0.1)], 0.18, 0.24, rot=(0, 0, -90))    # -> right (+X)
for sx in (1, -1):
    box("Black", (0.55 * sx, -0.21, Z0 + 0.12), (0.6, 0.07, 0.06), bev=0)  # black wing edges
box("Black", (0, -0.25, Z0 + 0.1), (0.4, 0.4, 0.15), bev=0.02)             # engine block
finalize()
