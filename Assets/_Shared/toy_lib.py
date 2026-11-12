# Shared helpers for toy build scripts (Assets/Toy_<Name>/build_<name>.py).
# A toy script sets NAME, COLLECTION, COLORS (part name -> sRGB tuple), optional SCALE and SMOOTH,
# then: exec(open(<this file>).read()); parts = new_parts(); ...box()/blob()/cyl()/prism()...; finalize()
# Every part is one object with one plain material (the Studio importer drops untextured colours,
# so colours are set in Studio from COLORS; mutations then tint per part).
# Faces Blender -Y (forward in Studio). Origin at the bottom centre after finalize().
import bpy, bmesh, math
from mathutils import Vector, Matrix, Euler

def new_parts():
    global parts
    parts = {k: bmesh.new() for k in COLORS}
    return parts

def _merge(part, t):
    bm = parts[part]
    vm = {v: bm.verts.new(v.co) for v in t.verts}
    for f in t.faces:
        bm.faces.new([vm[v] for v in f.verts])
    t.free()

def _place(t, c, rot):
    m = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
    bmesh.ops.transform(t, matrix=Matrix.Translation(Vector(c)) @ m, verts=t.verts)

def box(part, c, s, rot=(0, 0, 0), bev=0.04):
    t = bmesh.new()
    bmesh.ops.create_cube(t, size=1.0)
    bmesh.ops.scale(t, vec=Vector(s), verts=t.verts)
    b = min(bev, min(s) * 0.3)
    if b > 0:
        bmesh.ops.bevel(t, geom=list(t.verts) + list(t.edges), offset=b, segments=1, affect='EDGES', profile=0.5)
    _place(t, c, rot)
    _merge(part, t)

def blob(part, c, r, rot=(0, 0, 0), subdiv=3):
    """Ellipsoid: icosphere scaled by radii r (subdiv 2 = 80 tris, 3 = 320)."""
    t = bmesh.new()
    bmesh.ops.create_icosphere(t, subdivisions=subdiv, radius=1.0)
    bmesh.ops.scale(t, vec=Vector(r), verts=t.verts)
    _place(t, c, rot)
    _merge(part, t)

def cyl(part, c, r, depth, axis='Z', rot=(0, 0, 0), segs=16, r2=None):
    """Cylinder (or cone with r2) along an axis, then optional extra rotation."""
    t = bmesh.new()
    bmesh.ops.create_cone(t, cap_ends=True, cap_tris=False, segments=segs, radius1=r,
                          radius2=r if r2 is None else r2, depth=depth)
    if axis == 'X':
        bmesh.ops.rotate(t, cent=Vector(), matrix=Matrix.Rotation(math.radians(90), 4, 'Y'), verts=t.verts)
    elif axis == 'Y':
        bmesh.ops.rotate(t, cent=Vector(), matrix=Matrix.Rotation(math.radians(-90), 4, 'X'), verts=t.verts)
    _place(t, c, rot)
    _merge(part, t)

def prism(part, pts_yz, x0, x1, c=(0, 0, 0), rot=(0, 0, 0)):
    """Flat polygon in the YZ plane (list of (y, z)), extruded from x0 to x1 (sails, fins).
    Optional rot/c: e.g. rot=(0, 0, 90) turns it to face -Y (polygon in the XZ plane, y -> -x)."""
    t = bmesh.new()
    a = [t.verts.new((x0, y, z)) for y, z in pts_yz]
    b = [t.verts.new((x1, y, z)) for y, z in pts_yz]
    t.faces.new(a)
    t.faces.new(list(reversed(b)))
    n = len(a)
    for i in range(n):
        t.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    _place(t, c, rot)
    _merge(part, t)

def torus(part, c, R, r, rot=(0, 0, 0), seg=12, ring=5):
    """Ring lying flat (hole along Z), then rotated by rot (degrees) and moved to c."""
    t = bmesh.new()
    rows = []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        row = []
        for j in range(ring):
            b = 2 * math.pi * j / ring
            rr = R + r * math.cos(b)
            row.append(t.verts.new((rr * math.cos(a), rr * math.sin(a), r * math.sin(b))))
        rows.append(row)
    for i in range(seg):
        for j in range(ring):
            t.faces.new((rows[i][j], rows[(i + 1) % seg][j], rows[(i + 1) % seg][(j + 1) % ring], rows[i][(j + 1) % ring]))
    _place(t, c, rot)
    _merge(part, t)

def _lin(c):
    s = c / 255
    return ((s + 0.055) / 1.055) ** 2.4 if s > 0.04045 else s / 12.92

def finalize():
    scale = globals().get('SCALE', 1.0)
    smooth = globals().get('SMOOTH', ())
    col = bpy.data.collections.get(COLLECTION)
    if col:
        for o in list(col.objects):
            d = o.data; bpy.data.objects.remove(o, do_unlink=True)
            if d and d.users == 0: bpy.data.meshes.remove(d)
    else:
        col = bpy.data.collections.new(COLLECTION); bpy.context.scene.collection.children.link(col)
    # drop everything to the ground (lowest vertex at z = 0), then scale about the origin
    minz = min((v.co.z for bm in parts.values() for v in bm.verts), default=0.0)
    total = 0
    for pname, bm in parts.items():
        if len(bm.faces) == 0:
            bm.free(); continue
        for v in bm.verts:
            v.co.z -= minz
            v.co *= scale
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
        mname = NAME.replace('SM_Toy_', 'M_') + '_' + pname
        me = bpy.data.meshes.get(pname)
        if me: bpy.data.meshes.remove(me)
        me = bpy.data.meshes.new(pname)
        bm.to_mesh(me); bm.free()
        for p in me.polygons: p.use_smooth = pname in smooth
        mat = bpy.data.materials.get(mname) or bpy.data.materials.new(mname)
        mat.use_nodes = True
        bsdf = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        rgb = [_lin(c) for c in COLORS[pname]]
        bsdf.inputs[0].default_value = (*rgb, 1.0)
        bsdf.inputs['Roughness'].default_value = 0.35
        mat.diffuse_color = (*rgb, 1.0)
        me.materials.append(mat)
        ob = bpy.data.objects.new(pname, me)
        col.objects.link(ob)
        total += sum(len(p.vertices) - 2 for p in me.polygons)
    xs, ys, zs = [], [], []
    for o in col.objects:
        for v in o.data.vertices:
            xs.append(v.co.x); ys.append(v.co.y); zs.append(v.co.z)
    print(NAME, 'built:', total, 'tris, size', round(max(xs) - min(xs), 2), round(max(ys) - min(ys), 2),
          round(max(zs) - min(zs), 2), 'min z', round(min(zs), 3))
