# Rebuilds SM_Toy_Uncommon_BouncyBall: classic striped rubber bouncy ball (toy #5, Uncommon).
# A UV sphere split by latitude into colour parts (Ball, StripeA = wide yellow band, StripeB = thin
# white edge bands) so the stripes have clean edges, then tilted so the band runs at an angle.
# Plain materials: the Studio importer drops untextured colours, so each part's colour is set in Studio
# from COLORS, and mutations tint per part.
# Sized for the plot pods (3.8 x 3.7 top pad): ~2.4 studs across, sits on a small flat spot.
# Run in Blender (Text Editor or MCP). Creates collection "Toy_BouncyBall".
import bpy, bmesh, math, os
from mathutils import Vector, Matrix

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Toy_BouncyBall"
NAME = "SM_Toy_Uncommon_BouncyBall"

COLORS = {
    "Ball":    (240, 50, 140),   # hot pink
    "StripeA": (255, 215, 40),   # wide yellow band
    "StripeB": (250, 250, 250),  # thin white edge bands
}

RADIUS = 1.2
U_SEGS, V_SEGS = 32, 20    # sphere detail
FLAT = 0.1                 # flatten the very bottom so it sits on the pad
TILT = (-55, 35, 0)        # degrees: band crosses the front of the ball diagonally
# latitude bands (as sin(latitude) of the face centre): |s| < A -> yellow, A..B -> white
BAND_A, BAND_B = 0.24, 0.40

src = bmesh.new()
bmesh.ops.create_uvsphere(src, u_segments=U_SEGS, v_segments=V_SEGS, radius=RADIUS)

parts = {k: bmesh.new() for k in COLORS}
maps = {k: {} for k in COLORS}
rot = (Matrix.Rotation(math.radians(TILT[2]), 4, 'Z') @ Matrix.Rotation(math.radians(TILT[1]), 4, 'Y')
       @ Matrix.Rotation(math.radians(TILT[0]), 4, 'X'))
for f in src.faces:
    s = f.calc_center_median().z / RADIUS          # classify before tilting: clean ring edges
    if abs(s) < BAND_A:
        key = "StripeA"
    elif abs(s) < BAND_B:
        key = "StripeB"
    else:
        key = "Ball"
    bm, vm = parts[key], maps[key]
    vs = []
    for v in f.verts:
        if v.index not in vm:
            vm[v.index] = bm.verts.new(rot @ v.co)
        vs.append(vm[v.index])
    bm.faces.new(vs)
src.free()

bottom = -RADIUS + FLAT
for bm in parts.values():
    for v in bm.verts:
        if v.co.z < bottom:
            v.co.z = bottom
        v.co.z -= bottom                           # bottom at z = 0

# ---------- objects ----------
col = bpy.data.collections.get('Toy_BouncyBall')
if col:
    for o in list(col.objects):
        d = o.data; bpy.data.objects.remove(o, do_unlink=True)
        if d and d.users == 0: bpy.data.meshes.remove(d)
else:
    col = bpy.data.collections.new('Toy_BouncyBall'); bpy.context.scene.collection.children.link(col)

def lin(c):
    s = c / 255
    return ((s + 0.055) / 1.055) ** 2.4 if s > 0.04045 else s / 12.92

total = 0
for pname, bm in parts.items():
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    me = bpy.data.meshes.get(pname)
    if me: bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(pname)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    mname = 'M_BouncyBall_' + pname
    mat = bpy.data.materials.get(mname) or bpy.data.materials.new(mname)
    mat.use_nodes = True
    bsdf = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    rgb = [lin(c) for c in COLORS[pname]]
    bsdf.inputs[0].default_value = (*rgb, 1.0)
    bsdf.inputs['Roughness'].default_value = 0.25
    mat.diffuse_color = (*rgb, 1.0)
    me.materials.append(mat)
    ob = bpy.data.objects.new(pname, me)
    col.objects.link(ob)
    total += sum(len(p.vertices) - 2 for p in me.polygons)

xs, ys, zs = [], [], []
for o in col.objects:
    for v in o.data.vertices:
        xs.append(v.co.x); ys.append(v.co.y); zs.append(v.co.z)
print(NAME, 'built:', total, 'tris, size', round(max(xs) - min(xs), 2), round(max(ys) - min(ys), 2), round(max(zs) - min(zs), 2), 'min z', round(min(zs), 3))
