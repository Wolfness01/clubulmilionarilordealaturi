# SM_Toy_Uncommon_WaterGun: chunky cartoon water pistol standing on its grip (toy #12, Uncommon).
# Uses Assets/_Shared/toy_lib.py. Nozzle points Blender -Y. Bright toy colours, clearly not a real gun.
NAME = "SM_Toy_Uncommon_WaterGun"
COLLECTION = "Toy_WaterGun"
COLORS = {
    "Body":  (255, 130, 20),    # orange
    "Tank":  (70, 170, 240),    # blue water tank
    "Trim":  (255, 215, 40),    # yellow nozzle, cap, pump
    "Dark":  (40, 40, 48),      # trigger
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

box("Body", (0, 0.55, 0.62), (0.55, 0.75, 1.25), (12, 0, 0), bev=0.12)   # grip
box("Body", (0, -0.2, 1.5), (0.65, 2.2, 0.75), bev=0.18)                 # barrel body
box("Body", (0, 0.55, 1.15), (0.55, 0.6, 0.3), bev=0.08)                 # grip joint
cyl("Trim", (0, -1.42, 1.6), 0.2, 0.42, axis='Y', r2=0.14)               # nozzle
box("Dark", (0, 0.0, 0.98), (0.14, 0.16, 0.38), (-15, 0, 0), bev=0.04)   # trigger
box("Body", (0, -0.05, 0.98), (0.1, 0.5, 0.08), bev=0)                   # trigger guard bottom
box("Trim", (0, -0.85, 1.02), (0.5, 0.55, 0.42), bev=0.1)                # pump handle
cyl("Tank", (0, 0.25, 2.3), 0.48, 0.95, segs=18)                         # water tank
cyl("Trim", (0, 0.25, 2.83), 0.3, 0.12, segs=14)                         # tank cap
for sx in (1, -1):
    box("Trim", (0.34 * sx, -0.2, 1.5), (0.03, 1.6, 0.14), bev=0)        # side stripes
finalize()
