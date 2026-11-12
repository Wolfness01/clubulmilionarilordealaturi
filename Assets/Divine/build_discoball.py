# SM_Toy_Divine_DiscoBall: mirrored disco ball hanging from a curved chrome stand (toy #78, Divine).
# Uses Assets/_Shared/toy_lib.py. Mirror tiles: faces of a faceted sphere split into two silver tones.
NAME = "SM_Toy_Divine_DiscoBall"
COLLECTION = "Toy_DiscoBall"
COLORS = {
    "TileA":  (225, 230, 240),   # bright mirror tiles
    "TileB":  (150, 160, 180),   # darker mirror tiles
    "Stand":  (60, 60, 70),      # base + arc
    "Chrome": (205, 210, 220),   # cap, chain
    "Glow":   (255, 80, 200),    # pink light ring on the base (Neon in Studio)
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m
import bmesh
from mathutils import Vector

# disco ball: UV sphere, every face a separate tile, alternating light/dark in a checker
R, C = 0.95, Vector((0, 0, 2.15))
src = bmesh.new()
US, VS = 16, 10                                     # tile grid (keeps the ball under ~2,000 tris)
bmesh.ops.create_uvsphere(src, u_segments=US, v_segments=VS, radius=R)
for f in src.faces:
    c = f.calc_center_median()
    u = int((_m.atan2(c.y, c.x) + _m.pi) / (2 * _m.pi) * US)
    v = int((c.z + R) / (2 * R) * VS)
    part = "TileA" if (u + v) % 2 == 0 else "TileB"
    t = bmesh.new()
    t.faces.new([t.verts.new(C + v_.co * 1.0) for v_ in f.verts])
    # thin tile: extrude inward a little so each tile is a closed slab
    n = f.normal
    ext = bmesh.ops.extrude_face_region(t, geom=list(t.faces))
    for e in ext["geom"]:
        if isinstance(e, bmesh.types.BMVert):
            e.co -= n * 0.05
    bmesh.ops.recalc_face_normals(t, faces=t.faces)
    _merge(part, t)
src.free()
cyl("Chrome", (0, 0, 3.12), 0.14, 0.12, segs=10)                            # cap
cyl("Chrome", (0, 0, 3.3), 0.03, 0.3, segs=6)                               # chain
# stand: round base with a glow ring, upright pole and an arc over the top
cyl("Stand", (0.9, 0, 0.1), 0.6, 0.2, segs=18)
torus("Glow", (0.9, 0, 0.21), 0.5, 0.04, seg=18, ring=4)
cyl("Stand", (0.9, 0, 1.75), 0.06, 3.1, segs=8)
for k in range(6):
    a1, a2 = _m.pi * k / 6 / 2, _m.pi * (k + 1) / 6 / 2
    p = (0.9 * _m.cos(a1), 0, 3.3 + 0.15 * _m.sin(a1))
    q = (0.9 * _m.cos(a2), 0, 3.3 + 0.15 * _m.sin(a2))
    L = _m.dist(p, q)
    box("Stand", ((p[0] + q[0]) / 2, 0, (p[2] + q[2]) / 2), (L + 0.04, 0.1, 0.1), (0, -_m.degrees(_m.atan2(q[2] - p[2], q[0] - p[0])), 0), bev=0)
box("Stand", (0.45, 0, 3.42), (0.9, 0.1, 0.1), bev=0)                       # top arm to the hook
finalize()
