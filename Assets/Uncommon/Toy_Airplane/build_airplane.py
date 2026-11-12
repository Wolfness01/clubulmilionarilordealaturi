# SM_Toy_Uncommon_Airplane: chunky propeller toy plane on its wheels (toy #11, Uncommon).
# Uses Assets/_Shared/toy_lib.py. Nose points Blender -Y.
NAME = "SM_Toy_Uncommon_Airplane"
COLLECTION = "Toy_Airplane"
COLORS = {
    "Body":   (215, 35, 35),    # red fuselage, tail fin, stripes
    "Wings":  (245, 245, 245),  # white wings + tailplane
    "Window": (110, 190, 240),  # cockpit glass
    "Dark":   (35, 35, 40),     # propeller, wheels, struts
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

box("Body", (0, 0.1, 1.2), (0.75, 2.6, 0.75), bev=0.15)                  # fuselage
cyl("Body", (0, -1.3, 1.2), 0.37, 0.4, axis='Y', r2=0.28)                 # nose
cyl("Dark", (0, -1.55, 1.2), 0.14, 0.18, axis='Y', segs=12)               # prop hub
for a in (30, 120):
    box("Dark", (0, -1.66, 1.2), (0.16, 0.05, 1.35), (0, a, 0), bev=0.02) # propeller blades
box("Wings", (0, -0.25, 1.12), (3.3, 0.85, 0.12), bev=0.05)               # main wing
for sx in (1, -1):
    box("Body", (1.35 * sx, -0.25, 1.19), (0.35, 0.87, 0.03), bev=0)      # red wing tips
box("Window", (0, -0.45, 1.62), (0.55, 0.65, 0.35), (-10, 0, 0), bev=0.06)   # cockpit
box("Wings", (0, 1.25, 1.32), (1.35, 0.5, 0.1), bev=0.04)                 # tailplane
box("Body", (0, 1.25, 1.78), (0.1, 0.55, 0.75), bev=0.03)                 # tail fin
box("Wings", (0, 0.1, 1.58), (0.77, 0.3, 0.02), bev=0)                    # white band on the fuselage
for sx in (1, -1):
    box("Dark", (0.55 * sx, -0.4, 0.68), (0.08, 0.08, 0.6), (0, -12 * sx, 0), bev=0)   # struts
    cyl("Dark", (0.62 * sx, -0.4, 0.26), 0.26, 0.2, axis='X', segs=14)                  # wheels
cyl("Dark", (0, 1.25, 0.82), 0.12, 0.1, axis='X', segs=10)                 # tail wheel
box("Dark", (0, 1.25, 0.95), (0.05, 0.05, 0.25), bev=0)
finalize()
