# SM_Toy_Godly_RCTank: remote control toy tank with camo, tracks, turret and antenna (toy #62, Godly).
# Uses Assets/_Shared/toy_lib.py. Barrel points Blender -Y.
NAME = "SM_Toy_Godly_RCTank"
COLLECTION = "Toy_RCTank"
COLORS = {
    "Body":   (95, 120, 60),     # olive green
    "Camo":   (150, 125, 80),    # sand camo patches
    "Tracks": (40, 40, 45),
    "Wheels": (110, 115, 120),
    "Metal":  (60, 62, 70),      # barrel, antenna, hatches
    "Light":  (255, 70, 60),     # red RC light on the antenna
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

for sx in (1, -1):
    box("Tracks", (0.95 * sx, 0.2, 0.38), (0.5, 3.0, 0.62), bev=0.22)      # track loops
    for k in range(5):
        cyl("Wheels", (1.21 * sx, -0.75 + 0.5 * k, 0.36), 0.2, 0.04, axis='X', segs=10)   # road wheels
    box("Body", (0.95 * sx, 0.2, 0.75), (0.6, 3.05, 0.1), bev=0.03)        # track guards
box("Body", (0, 0.25, 0.75), (1.45, 2.8, 0.6), bev=0.12)                   # hull
box("Body", (0, -1.15, 0.62), (1.45, 0.4, 0.4), (35, 0, 0), bev=0.08)      # sloped glacis
cyl("Body", (0, 0.35, 1.3), 0.7, 0.45, segs=16, r2=0.55)                   # turret
box("Body", (0, 0.1, 1.3), (1.0, 1.0, 0.42), bev=0.12)
cyl("Metal", (0, -0.95, 1.33), 0.09, 1.5, axis='Y', segs=10)               # barrel
cyl("Metal", (0, -1.7, 1.33), 0.13, 0.22, axis='Y', segs=10)               # muzzle brake
cyl("Metal", (0.25, 0.55, 1.58), 0.18, 0.08, segs=12)                      # hatch
cyl("Metal", (-0.35, 0.65, 2.1), 0.025, 1.1, segs=6)                       # antenna
blob("Light", (-0.35, 0.65, 2.68), (0.07, 0.07, 0.07), subdiv=1)
for (x, y, z, sx_, sy_) in ((0.4, 0.8, 1.06, 0.4, 0.55), (-0.45, -0.3, 1.06, 0.35, 0.45), (0.2, -0.05, 1.52, 0.35, 0.3),
                            (-0.3, 0.45, 1.52, 0.3, 0.25), (0.5, -0.6, 1.06, 0.3, 0.35)):
    box("Camo", (x, y, z), (sx_, sy_, 0.03), bev=0)                        # camo patches on top
finalize()
