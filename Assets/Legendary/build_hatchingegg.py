# SM_Toy_Legendary_HatchingEgg: big speckled egg in a nest, starting to crack, with light glowing through
# the cracks (toy #39 "Hatching Egg Pet", Legendary). Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Legendary_HatchingEgg"
COLLECTION = "Toy_HatchingEgg"
SMOOTH = ("Egg",)
COLORS = {
    "Egg":      (120, 190, 245),   # pale blue egg + loose shell pieces
    "Speckles": (55, 110, 205),
    "Crack":    (255, 205, 80),    # glowing cracks (Neon in Studio)
    "Nest":     (190, 140, 70),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

# nest
torus("Nest", (0, 0, 0.3), 0.95, 0.32, seg=16, ring=6)
cyl("Nest", (0, 0, 0.12), 0.95, 0.22, segs=16)
for k in range(10):
    a = 2 * _m.pi * k / 10
    box("Nest", (1.15 * _m.cos(a), 1.15 * _m.sin(a), 0.38), (0.5, 0.07, 0.07), (0, 25, _m.degrees(a) + 70), bev=0)   # straw

# the egg
RX, RY, RZ, CZ = 0.85, 0.85, 1.15, 1.45
blob("Egg", (0, 0, CZ), (RX, RY, RZ), subdiv=4)

def surf(a_deg, z, out=0.025):
    """Point on the egg surface at angle a (degrees, 0 = +X, -90 = front) and height z, pushed out a bit."""
    t = max(-0.999, min(0.999, (z - CZ) / RZ))
    r = RX * _m.sqrt(1 - t * t) + out
    a = _m.radians(a_deg)
    return (r * _m.cos(a), r * _m.sin(a), z)

def crack(path, w=0.045):
    """Glowing zig-zag crack through a list of (angle, z) points, half sunk into the shell."""
    pts = [surf(a, z, out=0.0) for a, z in path]
    for p, q in zip(pts, pts[1:]):
        L = _m.dist(p, q)
        mid = tuple((p[i] + q[i]) / 2 for i in range(3))
        yaw = _m.degrees(_m.atan2(q[1] - p[1], q[0] - p[0]))
        pitch = _m.degrees(_m.atan2(q[2] - p[2], _m.hypot(q[0] - p[0], q[1] - p[1])))
        box("Crack", mid, (L + 0.03, w, w), (0, -pitch, yaw), bev=0)

# a ring of zig-zag cracks around the upper part, plus branches running down the front
crack([(a, 1.95 + (0.09 if i % 2 else -0.09)) for i, a in enumerate(range(-200, 25, 15))])
crack([(-95, 1.9), (-88, 1.7), (-100, 1.52), (-90, 1.32), (-98, 1.15)])
crack([(-50, 1.97), (-42, 1.78), (-55, 1.62), (-46, 1.48)])
crack([(-140, 1.88), (-150, 1.7), (-138, 1.58)])
# small glowing chip near the top front: a light patch sunk into the shell, with short cracks around it
blob("Crack", surf(-75, 2.15, out=-0.12), (0.2, 0.2, 0.15), subdiv=2)
crack([(-90, 2.32), (-80, 2.2), (-92, 2.1)])
crack([(-60, 2.3), (-68, 2.2), (-58, 2.08)])
# speckles: small, mostly sunk into the shell so they read as painted dots
for (a, z) in ((-120, 1.1), (-60, 1.3), (-20, 0.95), (30, 1.5), (110, 1.2), (160, 1.6), (-170, 1.0), (70, 2.1), (-10, 1.7), (-130, 1.55)):
    blob("Speckles", surf(a, z, out=-0.04), (0.08, 0.08, 0.08), subdiv=1)
# broken shell pieces on the nest
for (x, y, rot) in ((0.95, -0.7, (20, 0, 30)), (-0.9, -0.65, (-25, 10, -40)), (0.3, -1.0, (35, 0, 10))):
    blob("Egg", (x, y, 0.55), (0.2, 0.16, 0.06), rot, subdiv=1)
finalize()
