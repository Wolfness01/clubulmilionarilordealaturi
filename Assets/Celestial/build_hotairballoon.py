# SM_Toy_Celestial_HotAirBalloon: striped toy hot air balloon with a wicker basket and glowing burner
# (toy #88 "Toy Hot Air Balloon", Celestial). Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Celestial_HotAirBalloon"
COLLECTION = "Toy_HotAirBalloon"
SCALE = 0.92
SMOOTH = ("Flame",)          # panels stay flat-shaded (smooth shading made them look lumpy)
COLORS = {
    "Red":    (225, 45, 50),     # envelope stripes
    "Yellow": (255, 205, 40),
    "Blue":   (40, 110, 225),
    "Basket": (165, 115, 60),    # wicker basket
    "Rope":   (210, 190, 150),
    "Metal":  (80, 82, 90),      # burner
    "Flame":  (255, 140, 30),    # burner flame (Neon in Studio)
}
STRIPES = ["Red", "Yellow", "Blue", "Yellow"]
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m
import bmesh
from mathutils import Vector

# basket on the pad
box("Basket", (0, 0, 0.4), (0.9, 0.9, 0.8), bev=0.08)
box("Basket", (0, 0, 0.82), (0.98, 0.98, 0.1), bev=0.04)                    # rim
for k in range(3):
    box("Rope", (0, 0, 0.2 + 0.22 * k), (0.92, 0.92, 0.03), bev=0)          # wicker bands
# burner + flame
box("Metal", (0, 0, 1.45), (0.35, 0.35, 0.2), bev=0.03)
cyl("Flame", (0, 0, 1.75), 0.14, 0.45, segs=10, r2=0.04)
# ropes from the basket corners up to the envelope
for sx in (1, -1):
    for sy in (1, -1):
        p, q = (0.42 * sx, 0.42 * sy, 0.85), (0.55 * sx, 0.55 * sy, 2.05)
        L = _m.dist(p, q)
        box("Rope", ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, (p[2] + q[2]) / 2), (0.03, 0.03, L),
            (-_m.degrees(_m.atan2(q[1] - p[1], q[2] - p[2])), _m.degrees(_m.atan2(q[0] - p[0], q[2] - p[2])), 0), bev=0)
# envelope: UV sphere stretched into a balloon shape, faces split into vertical colour gores
CZ, R = 3.05, 1.3
src = bmesh.new()
bmesh.ops.create_uvsphere(src, u_segments=16, v_segments=12, radius=1.0)
for v in src.verts:
    z = v.co.z
    shrink = 1.0 if z > -0.2 else 0.55 + 0.45 * (z + 1) / 0.8      # taper toward the bottom opening
    v.co.x *= R * shrink; v.co.y *= R * shrink
    v.co.z = CZ + z * R * 0.95
for f in src.faces:
    c = f.calc_center_median()
    u = int((_m.atan2(c.y, c.x) + _m.pi) / (2 * _m.pi) * 16)
    part = STRIPES[u % 4]
    n = f.normal.copy()
    t = bmesh.new()
    t.faces.new([t.verts.new(v.co) for v in f.verts])
    ext = bmesh.ops.extrude_face_region(t, geom=list(t.faces))          # give each panel a little thickness
    for e in ext["geom"]:
        if isinstance(e, bmesh.types.BMVert):
            e.co -= n * 0.05
    bmesh.ops.recalc_face_normals(t, faces=t.faces)
    _merge(part, t)
src.free()
finalize()
