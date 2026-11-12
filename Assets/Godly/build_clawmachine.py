# SM_Toy_Godly_ClawMachine: mini claw machine with a glass box, hanging claw and prizes (toy #64, Godly).
# Uses Assets/_Shared/toy_lib.py. Controls face Blender -Y.
NAME = "SM_Toy_Godly_ClawMachine"
COLLECTION = "Toy_ClawMachine"
SMOOTH = ("PrizeA", "PrizeB", "PrizeC")
COLORS = {
    "Cabinet": (245, 110, 180),  # pink cabinet
    "Trim":    (255, 215, 50),   # yellow trim, joystick ball
    "Glass":   (200, 230, 250),  # glass box (Glass + transparency in Studio)
    "Metal":   (195, 200, 210),  # claw, gantry, posts
    "Dark":    (40, 40, 48),     # chute, panel
    "Lights":  (60, 230, 255),   # marquee lights
    "PrizeA":  (120, 200, 255),  # prize balls / plush blobs
    "PrizeB":  (255, 160, 70),
    "PrizeC":  (150, 90, 220),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

box("Cabinet", (0, 0, 0.65), (1.9, 1.9, 1.3), bev=0.1)                  # lower cabinet
box("Dark", (0.45, -0.96, 0.55), (0.55, 0.04, 0.5), bev=0)              # prize chute door
box("Cabinet", (0, -0.7, 1.4), (1.9, 0.6, 0.2), (12, 0, 0), bev=0.04)  # control panel
box("Dark", (0, -0.7, 1.52), (1.6, 0.4, 0.02), (12, 0, 0), bev=0)
cyl("Metal", (-0.45, -0.7, 1.65), 0.04, 0.25, segs=6)                   # joystick
blob("Trim", (-0.45, -0.7, 1.8), (0.1, 0.1, 0.1), subdiv=2)
cyl("Trim", (0.35, -0.72, 1.56), 0.1, 0.06, segs=10)                    # grab button
for sx in (1, -1):
    for sy in (1, -1):
        box("Metal", (0.9 * sx, 0.9 * sy, 2.2), (0.08, 0.08, 1.8), bev=0)   # glass box corner posts
box("Glass", (0, 0, 2.2), (1.78, 1.78, 1.78), bev=0)                    # glass box
box("Cabinet", (0, 0, 3.25), (1.95, 1.95, 0.3), bev=0.06)               # top
box("Trim", (0, -0.99, 3.25), (1.7, 0.03, 0.2), bev=0)                  # marquee
for x in (-0.6, -0.3, 0.0, 0.3, 0.6):
    blob("Lights", (x, -1.0, 3.25), (0.06, 0.04, 0.06), subdiv=1)
# gantry + claw hanging down
box("Metal", (0, 0.1, 3.02), (1.7, 0.08, 0.08), bev=0)
box("Metal", (0.1, 0.1, 3.0), (0.25, 0.25, 0.12), bev=0.02)
cyl("Metal", (0.1, 0.1, 2.75), 0.02, 0.5, segs=6)                       # cable
cyl("Metal", (0.1, 0.1, 2.45), 0.12, 0.15, segs=10)                     # claw head
for k, (dx, dy) in enumerate(((0.12, 0), (-0.06, 0.1), (-0.06, -0.1))):
    box("Metal", (0.1 + dx, 0.1 + dy, 2.28), (0.04, 0.04, 0.3), (dy * 150, -dx * 150, 0), bev=0)   # prongs
# prize pile on the floor of the glass box
for (x, y, z, p) in ((-0.5, 0.4, 1.5, "PrizeA"), (-0.2, 0.55, 1.48, "PrizeB"), (0.15, 0.5, 1.52, "PrizeC"), (0.5, 0.35, 1.5, "PrizeA"),
                     (-0.55, -0.1, 1.48, "PrizeC"), (-0.15, 0.1, 1.5, "PrizeA"), (0.3, 0.0, 1.47, "PrizeB"), (0.6, -0.25, 1.5, "PrizeC"),
                     (-0.3, 0.3, 1.75, "PrizeB"), (0.1, 0.3, 1.78, "PrizeA")):
    blob(p, (x, y, z), (0.22, 0.22, 0.2), subdiv=2)
finalize()
