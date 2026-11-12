# SM_Toy_Legendary_SnowballBlaster: candy-cane striped snowball launcher with a hopper full of snowballs
# (toy #40, Legendary). Uses Assets/_Shared/toy_lib.py. Muzzle points Blender -Y.
NAME = "SM_Toy_Legendary_SnowballBlaster"
COLLECTION = "Toy_SnowballBlaster"
SCALE = 0.9
SMOOTH = ("Snow",)
COLORS = {
    "Body":   (215, 40, 45),     # red
    "Trim":   (245, 245, 245),   # white candy stripes
    "Dark":   (40, 40, 48),
    "Hopper": (170, 215, 245),   # icy clear hopper
    "Snow":   (250, 252, 255),   # snowballs
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

box("Dark", (0, 0.85, 0.65), (0.55, 0.75, 1.3), (12, 0, 0), bev=0.12)    # grip
box("Body", (0, 0.1, 1.55), (0.8, 2.4, 0.8), bev=0.2)                    # body
cyl("Body", (0, -1.3, 1.6), 0.42, 0.6, axis='Y', segs=16, r2=0.48)       # wide muzzle
cyl("Trim", (0, -1.62, 1.6), 0.5, 0.08, axis='Y', segs=16)               # muzzle ring
cyl("Snow", (0, -1.55, 1.6), 0.36, 0.2, axis='Y', segs=14)               # snowball loaded
for k in range(5):                                                       # candy stripes
    box("Trim", (0, -0.85 + 0.42 * k, 1.55), (0.82, 0.12, 0.82), (0, 0, 0), bev=0.05)
box("Dark", (0, 0.35, 1.0), (0.14, 0.18, 0.38), (-15, 0, 0), bev=0.04)   # trigger
# hopper on top full of snowballs
cyl("Hopper", (0, 0.0, 2.35), 0.55, 0.8, segs=16, r2=0.7)
cyl("Trim", (0, 0.0, 2.78), 0.72, 0.08, segs=16)
for (x, y, z, r) in ((0, 0, 2.3, 0.26), (0.28, 0.15, 2.45, 0.22), (-0.27, 0.12, 2.48, 0.22), (0.1, -0.3, 2.55, 0.22),
                     (-0.15, -0.2, 2.75, 0.2), (0.2, 0.3, 2.8, 0.2), (0, 0.05, 2.95, 0.22)):
    blob("Snow", (x, y, z), (r, r, r), subdiv=2)
finalize()
