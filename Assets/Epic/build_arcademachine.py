# SM_Toy_Epic_ArcadeMachine: mini arcade cabinet with glowing screen, joystick and buttons (toy #35, Epic).
# Generic, no game logos. Uses Assets/_Shared/toy_lib.py. Screen faces Blender -Y.
NAME = "SM_Toy_Epic_ArcadeMachine"
COLLECTION = "Toy_ArcadeMachine"
COLORS = {
    "Cabinet": (115, 45, 200),   # purple cabinet
    "Stripe":  (255, 80, 170),   # pink side art stripes
    "Panel":   (35, 35, 42),     # control panel, screen bezel
    "Screen":  (40, 200, 255),   # glowing screen
    "Pixels":  (255, 230, 60),   # little pixel invader on the screen + marquee light
    "Buttons": (230, 40, 45),    # red buttons + joystick ball
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

box("Cabinet", (0, 0.15, 0.9), (1.7, 1.4, 1.8), bev=0.06)                # lower cabinet
box("Cabinet", (0, 0.35, 2.55), (1.7, 1.0, 1.5), bev=0.06)               # upper cabinet
box("Panel", (0, -0.45, 1.88), (1.6, 0.7, 0.18), (12, 0, 0), bev=0.04)   # control panel shelf (front lower)
box("Panel", (0, -0.16, 2.6), (1.45, 0.06, 1.1), (8, 0, 0), bev=0)       # screen bezel
box("Screen", (0, -0.2, 2.6), (1.2, 0.04, 0.88), (8, 0, 0), bev=0)       # screen
for (x, z) in ((-0.15, 2.75), (0.15, 2.75), (-0.25, 2.62), (0.0, 2.62), (0.25, 2.62), (-0.2, 2.5), (0.2, 2.5)):
    box("Pixels", (x, -0.235, z), (0.1, 0.02, 0.1), (8, 0, 0), bev=0)    # pixel invader
box("Panel", (0, 0.35, 3.45), (1.7, 1.05, 0.3), bev=0.05)                # top
box("Pixels", (0, -0.18, 3.42), (1.5, 0.04, 0.22), bev=0)                # glowing marquee
cyl("Panel", (-0.4, -0.5, 2.06), 0.04, 0.3, segs=8)                       # joystick stick
blob("Buttons", (-0.4, -0.5, 2.24), (0.1, 0.1, 0.1), subdiv=2)            # joystick ball
for x in (0.15, 0.4, 0.65):
    cyl("Buttons", (x, -0.5, 1.98), 0.09, 0.08, segs=10)                  # buttons
box("Panel", (0, -0.57, 0.85), (0.6, 0.03, 0.35), bev=0)                  # coin door
box("Pixels", (0, -0.59, 0.9), (0.08, 0.02, 0.18), bev=0)                 # coin slot light
for sx in (1, -1):
    box("Stripe", (0.86 * sx, 0.2, 1.6), (0.02, 0.25, 2.6), (12, 0, 0), bev=0)   # side art
    box("Stripe", (0.86 * sx, 0.55, 1.4), (0.02, 0.15, 2.0), (12, 0, 0), bev=0)
finalize()
