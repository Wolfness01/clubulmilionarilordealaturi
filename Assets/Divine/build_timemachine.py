# SM_Toy_Divine_TimeMachine: steampunk time machine: brass seat inside spinning gyroscope rings around a
# glowing core, with dials and a lever (toy #77, Divine). Uses Assets/_Shared/toy_lib.py. Seat faces Blender -Y.
NAME = "SM_Toy_Divine_TimeMachine"
COLLECTION = "Toy_TimeMachine"
SMOOTH = ("Core",)
COLORS = {
    "Brass":  (215, 165, 60),    # brass rings + frame
    "Copper": (185, 95, 50),     # copper pipes, gears
    "Wood":   (110, 65, 35),     # base platform
    "Seat":   (150, 30, 45),     # red velvet seat
    "Core":   (90, 230, 255),    # glowing time core (Neon in Studio)
    "Dials":  (245, 240, 225),   # dial faces
    "Dark":   (40, 40, 45),      # dial hands, lever knob
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

cyl("Wood", (0, 0, 0.12), 1.55, 0.24, segs=24)                             # round base platform
torus("Brass", (0, 0, 0.25), 1.55, 0.06, seg=24, ring=4)
cyl("Brass", (0, 0, 0.5), 0.35, 0.3, segs=14)                              # pedestal
# glowing core inside three gyroscope rings at different angles
CZ = 2.15
blob("Core", (0, 0.3, CZ), (0.45, 0.45, 0.45), subdiv=3)
for rot in ((90, 0, 0), (90, 0, 60), (90, 0, -60), (20, 0, 0)):
    torus("Brass", (0, 0.3, CZ), 1.25 if rot[0] == 90 else 1.05, 0.06, rot=rot, seg=28, ring=4)
for sx in (1, -1):
    box("Brass", (1.25 * sx, 0.3, (CZ + 0.3) / 2), (0.1, 0.1, CZ - 0.3), bev=0)    # ring supports
# seat in front of the core
box("Seat", (0, -0.45, 1.0), (0.8, 0.7, 0.18), bev=0.06)
box("Seat", (0, -0.12, 1.4), (0.8, 0.15, 0.75), bev=0.06)
box("Brass", (0, -0.45, 0.75), (0.15, 0.15, 0.35), bev=0)
# control console with dials + lever
box("Copper", (0.95, -0.7, 0.85), (0.5, 0.4, 0.9), (0, 0, 20), bev=0.05)
for k, z in enumerate((1.05, 0.7)):
    cyl("Dials", (0.95, -0.92, z), 0.13, 0.04, axis='Y', rot=(0, 0, 20), segs=12)
    box("Dark", (0.95, -0.95, z + 0.04), (0.02, 0.02, 0.1), (0, 30 + 40 * k, 20), bev=0)
cyl("Dark", (1.05, -0.62, 1.55), 0.03, 0.55, rot=(25, 0, 0), segs=6)        # lever
blob("Seat", (1.05, -0.74, 1.8), (0.08, 0.08, 0.08), subdiv=1)
# copper pipes and gears on the base
for a in (30, 150, 270):
    x, y = 1.15 * _m.cos(_m.radians(a)), 1.15 * _m.sin(_m.radians(a))
    cyl("Copper", (x, y, 0.45), 0.18, 0.1, segs=10)                          # gears
    torus("Copper", (x, y, 0.45), 0.18, 0.04, seg=10, ring=3)
cyl("Copper", (-0.9, 0.6, 0.9), 0.06, 1.2, rot=(0, -30, 0), segs=8)          # pipe
finalize()
