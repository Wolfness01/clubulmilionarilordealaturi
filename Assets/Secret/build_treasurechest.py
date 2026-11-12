# SM_Toy_Secret_TreasureChest: wooden pirate treasure chest, lid open, overflowing with gold coins and gems
# (toy #68, Secret). Uses Assets/_Shared/toy_lib.py. Opening faces Blender -Y.
NAME = "SM_Toy_Secret_TreasureChest"
COLLECTION = "Toy_TreasureChest"
SMOOTH = ("Pearls",)
COLORS = {
    "Wood":   (140, 80, 40),     # chest wood
    "Bands":  (60, 60, 68),      # iron bands
    "Gold":   (245, 195, 50),    # coins + lock + corner caps
    "Ruby":   (220, 30, 60),
    "Sapph":  (40, 90, 230),
    "Emer":   (40, 190, 100),
    "Pearls": (245, 240, 230),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m, random as _r

rng = _r.Random(68)
W, D, H = 2.6, 1.7, 1.2
box("Wood", (0, 0, H / 2), (W, D, H), bev=0.08)                       # chest body
for x in (-0.95, 0.95):
    box("Bands", (x, 0, H / 2), (0.14, D + 0.04, H + 0.02), bev=0)     # iron bands
box("Bands", (0, 0, 0.1), (W + 0.04, D + 0.04, 0.12), bev=0)
for sx in (1, -1):
    for sy in (1, -1):
        box("Gold", (sx * (W / 2 - 0.05), sy * (D / 2 - 0.05), H - 0.08), (0.18, 0.18, 0.18), bev=0.03)   # corner caps
box("Gold", (0, -D / 2 - 0.03, H - 0.25), (0.3, 0.06, 0.35), bev=0.03)   # lock plate
box("Bands", (0, -D / 2 - 0.06, H - 0.3), (0.08, 0.03, 0.12), bev=0)    # keyhole
# flat box lid, hinged on the back top edge and standing open (rotated -100 deg about the hinge)
LT = 0.35                                                    # lid thickness
OPEN = -100
def hinge(dy, dz):
    """Closed-lid offset (dy from the hinge toward the front is negative, dz up) -> open position."""
    r = _m.radians(OPEN)
    return (D / 2 + dy * _m.cos(r) - dz * _m.sin(r), H + dy * _m.sin(r) + dz * _m.cos(r))
y, z = hinge(-D / 2, LT / 2)
box("Wood", (0, y, z), (W, D, LT), (OPEN, 0, 0), bev=0.08)               # lid
for x in (-0.95, 0.95):
    box("Bands", (x, y, z), (0.14, D + 0.04, LT + 0.02), (OPEN, 0, 0), bev=0)   # iron bands over the lid
y, z = hinge(-D + 0.02, LT / 2)
box("Bands", (0, y, z), (W + 0.04, 0.06, LT + 0.04), (OPEN, 0, 0), bev=0)      # iron edge on the lid's front
for sx in (1, -1):
    y, z = hinge(-D + 0.05, LT / 2)
    box("Gold", (sx * (W / 2 - 0.05), y, z), (0.18, 0.18, 0.18), (OPEN, 0, 0), bev=0.03)   # lid corner caps
y, z = hinge(-D + 0.03, LT / 2 + 0.05)
box("Gold", (0, y, z), (0.28, 0.06, 0.25), (OPEN, 0, 0), bev=0.02)            # lock hasp on the lid
# treasure heaped up out of the chest
blob("Gold", (0, -0.05, H + 0.05), (1.15, 0.72, 0.35), subdiv=2)
for k in range(22):
    a = rng.uniform(0, 2 * _m.pi)
    r = rng.uniform(0, 1.0)
    x, y = r * 1.05 * _m.cos(a), r * 0.6 * _m.sin(a) - 0.05
    z = H + 0.05 + 0.32 * _m.sqrt(max(0.0, 1 - r * r)) + 0.03
    cyl("Gold", (x, y, z), 0.13, 0.04, rot=(rng.uniform(-30, 30), rng.uniform(-30, 30), 0), segs=10)   # coins on the heap
for (x, y, z, part) in ((-0.5, -0.45, H + 0.35, "Ruby"), (0.45, -0.3, H + 0.38, "Sapph"), (0.05, -0.2, H + 0.45, "Emer"),
                        (0.8, -0.5, H + 0.15, "Ruby"), (-0.85, -0.2, H + 0.2, "Sapph")):
    blob(part, (x, y, z), (0.13, 0.13, 0.13), subdiv=1)                  # gems
for k in range(9):                                                       # pearl necklace draped over the front
    a = _m.pi * k / 8
    blob("Pearls", (-0.7 + 1.4 * k / 8, -D / 2 - 0.08, H - 0.05 - 0.35 * _m.sin(a)), (0.07, 0.07, 0.07), subdiv=1)
for (x, y) in ((1.2, -1.05), (0.9, -1.2), (-1.15, -1.0)):
    cyl("Gold", (x, y, 0.03), 0.13, 0.05, segs=10)                       # coins spilled on the pad
finalize()
