# Rebuilds SM_Toy_Uncommon_RacingCar: chunky toy sports racer (toy #2, Uncommon). Generic design,
# no brand, no logos. Faces Blender -Y (forward in Studio). Origin at the bottom centre.
# Built as one object per colour (Body, Stripes, Windows, Wheels, Rims, Lights) with plain
# materials: the Studio importer drops untextured colours, so each part's colour is set in Studio
# from COLORS below, and mutations recolour every part at once.
# Sized for the plot pods (3.8 x 3.7 top pad): ~1.9 x 3.45 footprint, ~1.25 tall.
# Run in Blender (Text Editor or MCP). Creates collection "Toy_RacingCar".
import bpy, bmesh, math, os
from mathutils import Vector, Matrix, Euler

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Toy_RacingCar"
NAME = "SM_Toy_Uncommon_RacingCar"

# Default colours (set on the MeshParts in Studio after import)
COLORS = {
    "Body":    (30, 105, 220),   # racing blue
    "Stripes": (245, 245, 245),  # white
    "Windows": (25, 30, 40),     # dark tinted glass
    "Wheels":  (28, 28, 30),     # tyres
    "Rims":    (190, 195, 205),  # silver
    "Lights":  (255, 225, 120),  # headlights
}

parts = {k: bmesh.new() for k in COLORS}

def box(part, c, s, rot=(0, 0, 0), bev=0.04):
    t = bmesh.new()
    bmesh.ops.create_cube(t, size=1.0)
    bmesh.ops.scale(t, vec=Vector(s), verts=t.verts)
    if bev > 0:
        bmesh.ops.bevel(t, geom=list(t.verts) + list(t.edges), offset=bev, segments=1, affect='EDGES', profile=0.5)
    m = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
    bmesh.ops.transform(t, matrix=Matrix.Translation(Vector(c)) @ m, verts=t.verts)
    merge(part, t)

def cyl_x(part, c, r, w, segs=16):
    """Cylinder lying along X (a wheel)."""
    t = bmesh.new()
    bmesh.ops.create_cone(t, cap_ends=True, cap_tris=False, segments=segs, radius1=r, radius2=r, depth=w)
    bmesh.ops.rotate(t, cent=Vector((0, 0, 0)), matrix=Matrix.Rotation(math.radians(90), 4, 'Y'), verts=t.verts)
    bmesh.ops.translate(t, vec=Vector(c), verts=t.verts)
    merge(part, t)

def merge(part, t):
    bm = parts[part]
    vm = {v: bm.verts.new(v.co) for v in t.verts}
    for f in t.faces:
        bm.faces.new([vm[v] for v in f.verts])
    t.free()

# ---------- body ----------
box("Body", (0, 0.05, 0.52), (1.6, 3.1, 0.5), bev=0.07)            # main chassis
box("Body", (0, -1.55, 0.44), (1.5, 0.45, 0.34), bev=0.08)         # low nose
box("Body", (0, 0.2, 0.98), (1.3, 1.45, 0.46), bev=0.08)           # cabin
for sx in (1, -1):
    for y in (-1.05, 1.05):
        box("Body", (0.78 * sx, y, 0.62), (0.2, 0.95, 0.22), bev=0.05)   # wheel-arch flares
box("Body", (0, 1.62, 0.6), (1.5, 0.12, 0.3), bev=0.03)            # rear bumper
# rear spoiler
for sx in (1, -1):
    box("Body", (0.5 * sx, 1.42, 0.92), (0.1, 0.12, 0.34), bev=0)
box("Body", (0, 1.48, 1.12), (1.8, 0.4, 0.08), (-8, 0, 0), bev=0.02)

# ---------- racing stripes (two white stripes, hood -> roof -> deck) ----------
for sx in (1, -1):
    x = 0.2 * sx
    box("Stripes", (x, -1.0, 0.775), (0.18, 1.35, 0.02), bev=0)   # hood
    box("Stripes", (x, -1.55, 0.615), (0.18, 0.4, 0.02), bev=0)   # nose
    box("Stripes", (x, 0.2, 1.215), (0.18, 1.3, 0.02), bev=0)     # roof
    box("Stripes", (x, 1.15, 0.775), (0.18, 0.5, 0.02), bev=0)    # rear deck
    box("Stripes", (x, 1.48, 1.165), (0.18, 0.38, 0.02), (-8, 0, 0), bev=0)  # spoiler
# side number roundel stand-in: a white disc on each door
for sx in (1, -1):
    t = bmesh.new()
    bmesh.ops.create_cone(t, cap_ends=True, cap_tris=False, segments=12, radius1=0.2, radius2=0.2, depth=0.02)
    bmesh.ops.rotate(t, cent=Vector((0, 0, 0)), matrix=Matrix.Rotation(math.radians(90), 4, 'Y'), verts=t.verts)
    bmesh.ops.translate(t, vec=Vector((0.805 * sx, 0.15, 0.55)), verts=t.verts)
    merge("Stripes", t)

# ---------- windows ----------
box("Windows", (0, -0.535, 1.0), (1.12, 0.04, 0.32), bev=0)        # windscreen
box("Windows", (0, 0.935, 1.0), (1.05, 0.04, 0.28), bev=0)         # rear window
for sx in (1, -1):
    box("Windows", (0.655 * sx, 0.2, 1.0), (0.04, 1.2, 0.28), bev=0)   # side windows

# ---------- wheels + rims ----------
for sx in (1, -1):
    for y in (-1.05, 1.05):
        cyl_x("Wheels", (0.8 * sx, y, 0.32), 0.32, 0.34)
        cyl_x("Rims", (0.83 * sx, y, 0.32), 0.17, 0.32, segs=10)

# ---------- lights ----------
for sx in (1, -1):
    box("Lights", (0.5 * sx, -1.78, 0.5), (0.3, 0.04, 0.14), bev=0)

# ---------- objects ----------
col = bpy.data.collections.get('Toy_RacingCar')
if col:
    for o in list(col.objects):
        d = o.data; bpy.data.objects.remove(o, do_unlink=True)
        if d and d.users == 0: bpy.data.meshes.remove(d)
else:
    col = bpy.data.collections.new('Toy_RacingCar'); bpy.context.scene.collection.children.link(col)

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
    for p in me.polygons: p.use_smooth = False
    mname = 'M_RacingCar_' + pname
    mat = bpy.data.materials.get(mname) or bpy.data.materials.new(mname)
    mat.use_nodes = True
    bsdf = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    rgb = [lin(c) for c in COLORS[pname]]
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
print(NAME, 'built:', total, 'tris, size', round(max(xs) - min(xs), 2), round(max(ys) - min(ys), 2), round(max(zs) - min(zs), 2), 'min z', round(min(zs), 3))
