# SM_Toy_Epic_MonsterTruck: lifted toy monster truck on huge tyres (toy #27, Epic). Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Epic_MonsterTruck"
COLLECTION = "Toy_MonsterTruck"
COLORS = {
    "Body":    (150, 215, 30),   # lime body
    "Flames":  (255, 120, 20),   # orange flame stripes
    "Tyres":   (28, 28, 30),
    "Chrome":  (195, 200, 210),  # rims, bumpers, exhausts
    "Springs": (255, 210, 40),   # yellow suspension
    "Windows": (30, 35, 45),
    "Lights":  (255, 235, 150),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

for sx in (1, -1):
    for y in (-1.05, 1.05):
        cyl("Tyres", (1.05 * sx, y, 0.65), 0.65, 0.6, axis='X', segs=18)
        for k in range(6):                                                     # chunky treads
            import math as _m
            a = 2 * _m.pi * k / 6
            box("Tyres", (1.05 * sx, y + 0.66 * _m.cos(a), 0.65 + 0.66 * _m.sin(a)), (0.62, 0.16, 0.12), (_m.degrees(a), 0, 0), bev=0)
        cyl("Chrome", (1.08 * sx + 0.25 * sx, y, 0.65), 0.32, 0.12, axis='X', segs=12)   # rims
        cyl("Springs", (0.6 * sx, y, 1.05), 0.13, 0.55, segs=10)                # suspension
box("Chrome", (0, -1.05, 0.65), (1.9, 0.12, 0.12), bev=0)                       # axles
box("Chrome", (0, 1.05, 0.65), (1.9, 0.12, 0.12), bev=0)
box("Body", (0, 0.05, 1.42), (1.6, 2.7, 0.42), bev=0.1)                         # chassis tub
box("Body", (0, -0.85, 1.72), (1.5, 0.95, 0.32), bev=0.1)                       # hood
box("Body", (0, 0.25, 1.95), (1.4, 1.1, 0.65), bev=0.1)                         # cab
box("Body", (0, 1.1, 1.72), (1.5, 0.75, 0.3), bev=0.08)                         # bed
box("Windows", (0, -0.31, 2.0), (1.2, 0.04, 0.42), bev=0)                       # windscreen
for sx in (1, -1):
    box("Windows", (0.705 * sx, 0.3, 2.02), (0.04, 0.8, 0.38), bev=0)          # side windows
    box("Flames", (0.81 * sx, 0.05, 1.42), (0.02, 1.9, 0.18), bev=0)           # side stripe
    box("Lights", (0.5 * sx, -1.33, 1.6), (0.3, 0.04, 0.16), bev=0)            # headlights
    cyl("Chrome", (0.55 * sx, 1.3, 2.1), 0.08, 0.6, segs=8)                    # exhaust stacks
box("Chrome", (0, -1.45, 1.35), (1.5, 0.12, 0.22), bev=0.03)                    # front bumper
box("Flames", (0, -0.85, 1.89), (0.5, 0.95, 0.02), bev=0)                       # hood stripe
box("Lights", (0, 0.25, 2.32), (1.0, 0.18, 0.1), bev=0.02)                      # roof light bar
finalize()
