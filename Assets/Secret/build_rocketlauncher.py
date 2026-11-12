# SM_Toy_Secret_RocketLauncher: foam toy rocket launcher with a rocket loaded, resting on its own front foot
# and grip (no display stand) (toy #74 "Toy Rocket Launcher", Secret). Toy colours, clearly a toy.
# Uses Assets/_Shared/toy_lib.py. Muzzle points Blender -Y.
NAME = "SM_Toy_Secret_RocketLauncher"
COLLECTION = "Toy_RocketLauncher"
SCALE = 0.95
COLORS = {
    "Tube":   (150, 70, 220),    # purple launch tube
    "Accent": (255, 140, 25),    # orange bands, grip
    "Dark":   (40, 40, 48),      # sight, foot, trigger
    "Rocket": (245, 245, 245),   # white foam rocket
    "Nose":   (230, 40, 50),     # red rocket nose + fins
    "Lens":   (90, 200, 255),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

Z = 0.95
cyl("Tube", (0, 0.1, Z), 0.36, 2.8, axis='Y', segs=16)                     # launch tube
for y in (-1.15, 0.0, 1.35):
    torus("Accent", (0, y, Z), 0.37, 0.05, rot=(90, 0, 0), seg=16, ring=4) # bands
cyl("Accent", (0, -1.3, Z), 0.42, 0.22, axis='Y', segs=16, r2=0.38)        # flared muzzle
cyl("Dark", (0, 1.52, Z), 0.38, 0.06, axis='Y', segs=16)                   # rear ring
# rocket sticking out of the front
cyl("Rocket", (0, -1.55, Z), 0.24, 0.5, axis='Y', segs=12)
cyl("Nose", (0, -2.0, Z), 0.02, 0.45, axis='Y', r2=0.24, segs=12)          # nose cone (point toward -Y)
for a in (0, 120, 240):
    box("Nose", (0, -1.4, Z), (0.03, 0.2, 0.7), (0, a, 0), bev=0)          # fins
# grips, sight
box("Accent", (0, 0.55, Z - 0.6), (0.24, 0.28, 0.62), (12, 0, 0), bev=0.06)    # rear grip (rests on the pad)
box("Accent", (0, -0.45, Z - 0.52), (0.22, 0.25, 0.45), (-10, 0, 0), bev=0.05) # front grip
box("Dark", (0, 0.4, Z - 0.42), (0.06, 0.1, 0.18), bev=0)                       # trigger
box("Dark", (0, -0.2, Z + 0.45), (0.14, 0.5, 0.18), bev=0.03)                   # sight
cyl("Lens", (0, -0.46, Z + 0.45), 0.06, 0.03, axis='Y', segs=10)
box("Dark", (0, -1.0, Z - 0.52), (0.3, 0.3, 0.86), bev=0.05)                    # front foot to the pad
finalize()
