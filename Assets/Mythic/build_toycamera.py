# SM_Toy_Mythic_ToyCamera: chunky toy instant camera on a mini tripod, photo sliding out (toy #50, Mythic).
# Generic, no brand. Uses Assets/_Shared/toy_lib.py. Lens points Blender -Y.
NAME = "SM_Toy_Mythic_ToyCamera"
COLLECTION = "Toy_ToyCamera"
COLORS = {
    "Body":   (225, 50, 60),     # red body
    "Panel":  (245, 245, 240),   # white front panel, photo border
    "Lens":   (35, 35, 42),      # lens barrel, tripod
    "Glass":  (80, 140, 220),    # lens glass
    "Flash":  (255, 245, 200),   # flash window
    "Photo":  (120, 200, 240),   # picture on the photo
    "Button": (255, 205, 40),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

# mini tripod
for k in range(3):
    a = _m.radians(90 + 120 * k)
    box("Lens", (0.45 * _m.cos(a), 0.45 * _m.sin(a), 0.55), (0.08, 0.08, 1.15), (_m.degrees(_m.cos(a)) * 0 + 22 * _m.sin(a), -22 * _m.cos(a), 0), bev=0)
cyl("Lens", (0, 0, 1.1), 0.25, 0.15, segs=12)
# camera body
box("Body", (0, 0, 1.85), (2.1, 1.1, 1.3), bev=0.2)
box("Panel", (0, -0.56, 1.75), (1.9, 0.04, 0.95), bev=0)                  # white front
cyl("Lens", (0, -0.75, 1.75), 0.5, 0.45, axis='Y', segs=20)              # lens barrel
torus("Panel", (0, -0.98, 1.75), 0.45, 0.04, rot=(90, 0, 0), seg=18, ring=4)
cyl("Glass", (0, -0.98, 1.75), 0.36, 0.04, axis='Y', segs=18)            # glass
blob("Panel", (-0.12, -1.0, 1.88), (0.07, 0.02, 0.07), subdiv=1)         # glint
box("Flash", (0.7, -0.58, 2.25), (0.45, 0.05, 0.28), bev=0)              # flash
box("Lens", (-0.7, -0.58, 2.25), (0.3, 0.05, 0.22), bev=0)               # viewfinder
cyl("Button", (0.75, 0.0, 2.55), 0.13, 0.1, segs=12)                     # shutter button
# instant photo sliding out of the top front slot
box("Panel", (0, -0.35, 2.75), (1.0, 0.04, 0.6), (-15, 0, 0), bev=0)
box("Photo", (0, -0.38, 2.8), (0.8, 0.02, 0.42), (-15, 0, 0), bev=0)
finalize()
