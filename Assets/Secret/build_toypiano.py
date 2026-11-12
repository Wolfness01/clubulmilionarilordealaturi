# SM_Toy_Secret_ToyPiano: little red toy grand piano with the lid propped open (toy #71, Secret).
# Uses Assets/_Shared/toy_lib.py. Keyboard faces Blender -Y.
NAME = "SM_Toy_Secret_ToyPiano"
COLLECTION = "Toy_ToyPiano"
COLORS = {
    "Body":   (200, 30, 40),     # glossy red
    "White":  (248, 248, 245),   # white keys
    "Black":  (25, 25, 30),      # black keys, legs, inside
    "Gold":   (235, 185, 50),    # strings, pedals, lid prop
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m
import bmesh
from mathutils import Vector, Matrix

# top-view outline of a grand piano: straight keyboard edge at the front (-Y), straight left side,
# curved tail on the right/back
O = [(-1.2, -1.0), (1.2, -1.0), (1.2, -0.2)]
for k in range(1, 10):
    t = k / 9
    O.append((1.2 - 1.1 * t, -0.2 + 1.55 * _m.sin(t * _m.pi / 2)))
O += [(-0.5, 1.4), (-1.2, 1.4)]

def slab(part, pts, z0, z1, M=None):
    """Vertical extrusion of a top-view polygon from z0 to z1, optionally transformed by matrix M."""
    t = bmesh.new()
    a = [t.verts.new((x, y, z0)) for x, y in pts]
    b = [t.verts.new((x, y, z1)) for x, y in pts]
    t.faces.new(list(reversed(a)))
    t.faces.new(b)
    n = len(a)
    for i in range(n):
        t.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    if M is not None:
        bmesh.ops.transform(t, matrix=M, verts=t.verts)
    _merge(part, t)

H0, H1 = 0.95, 1.55
slab("Body", O, H0, H1)                                                       # case
slab("Black", [(x * 0.9 - 0.02, y * 0.9 + 0.03) for x, y in O], H1 - 0.04, H1 + 0.005)   # dark inside
for k in range(6):
    box("Gold", (-0.6 + 0.2 * k, 0.15, H1 + 0.02), (0.03, 1.5, 0.02), bev=0)  # strings
for (x, y) in ((-1.05, -0.85), (1.05, -0.85), (-0.6, 1.25)):
    box("Black", (x, y, H0 / 2), (0.16, 0.16, H0), bev=0.03)                   # legs
box("Gold", (0, -0.75, 0.25), (0.35, 0.12, 0.05), bev=0)                       # pedals
box("Black", (0, -0.75, 0.6), (0.06, 0.06, 0.7), bev=0)                       # pedal rod
# keyboard
box("Body", (0, -1.2, H0 + 0.15), (2.4, 0.42, 0.3), bev=0.04)
for k in range(14):
    box("White", (-1.05 + 0.162 * k, -1.28, H0 + 0.33), (0.15, 0.36, 0.06), bev=0.01)
for k in range(13):
    if k % 7 in (2, 6):
        continue
    box("Black", (-0.97 + 0.162 * k, -1.2, H0 + 0.39), (0.08, 0.22, 0.06), bev=0)
box("Body", (0, -0.95, H1 + 0.18), (2.2, 0.08, 0.35), bev=0.02)               # music stand
# lid: same outline, hinged on the straight left edge (x = -1.2), propped open 35 degrees
ANG = 35
M = Matrix.Translation(Vector((-1.2, 0, H1 + 0.02))) @ Matrix.Rotation(_m.radians(-ANG), 4, 'Y') @ Matrix.Translation(Vector((1.2, 0, -(H1 + 0.02))))
slab("Body", O, H1 + 0.02, H1 + 0.08, M)
# prop stick from the case to the lid
tip = M @ Vector((0.9, 0.0, H1 + 0.02))
box("Gold", ((0.9 + tip.x) / 2, 0.0, (H1 + tip.z) / 2), (0.04, 0.04, tip.z - H1), (0, 0, 0), bev=0)
finalize()
