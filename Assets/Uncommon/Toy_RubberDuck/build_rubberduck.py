# Rebuilds SM_Toy_Uncommon_RubberDuck: classic bath rubber duck (toy #3, Uncommon).
# Faceted low-poly spheres for a chunky toy look. Faces Blender -Y (forward in Studio).
# One object per colour (Body, Beak, Eyes, Shine) with plain materials: the Studio importer drops
# untextured colours, so each part's colour is set in Studio from COLORS, and mutations tint per part.
# Sized for the plot pods (3.8 x 3.7 top pad): ~2.5 x 3.4 footprint, ~2.8 tall.
# Run in Blender (Text Editor or MCP). Creates collection "Toy_RubberDuck".
import bpy, bmesh, math, os
from mathutils import Vector, Matrix, Euler

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Toy_RubberDuck"
NAME = "SM_Toy_Uncommon_RubberDuck"
SCALE = 0.95   # keeps the beak-to-tail length inside the 3.7-stud pad

COLORS = {
    "Body":  (255, 200, 25),   # duck yellow
    "Beak":  (255, 115, 20),   # orange
    "Eyes":  (20, 20, 26),     # black
    "Shine": (255, 255, 255),  # eye highlights
}

parts = {k: bmesh.new() for k in COLORS}

def merge(part, t):
    bm = parts[part]
    vm = {v: bm.verts.new(v.co) for v in t.verts}
    for f in t.faces:
        bm.faces.new([vm[v] for v in f.verts])
    t.free()

def blob(part, c, r, subdiv=3, rot=(0, 0, 0), flat_bottom=None):
    """Low-poly ellipsoid (icosphere scaled by radii r). flat_bottom: clamp verts below this z."""
    t = bmesh.new()
    bmesh.ops.create_icosphere(t, subdivisions=subdiv, radius=1.0)
    bmesh.ops.scale(t, vec=Vector(r), verts=t.verts)
    m = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
    bmesh.ops.transform(t, matrix=Matrix.Translation(Vector(c)) @ m, verts=t.verts)
    if flat_bottom is not None:
        for v in t.verts:
            if v.co.z < flat_bottom:
                v.co.z = flat_bottom
    bmesh.ops.scale(t, vec=Vector((SCALE, SCALE, SCALE)), verts=t.verts)
    merge(part, t)

# ---------- body: big round belly, flat bottom so it sits on the pod ----------
blob("Body", (0, 0.2, 0.85), (1.2, 1.5, 0.9), flat_bottom=0.0)
blob("Body", (0, 1.45, 1.3), (0.45, 0.45, 0.5), subdiv=2, rot=(-35, 0, 0))     # perky tail
for sx in (1, -1):
    blob("Body", (1.12 * sx, 0.35, 1.0), (0.22, 0.8, 0.45), subdiv=2, rot=(-12, 0, 0))  # wings
# ---------- head ----------
blob("Body", (0, -0.75, 2.05), (0.78, 0.75, 0.75))
# ---------- beak (two halves, slightly open smile) ----------
blob("Beak", (0, -1.48, 1.98), (0.48, 0.42, 0.14), subdiv=2, rot=(-6, 0, 0))
blob("Beak", (0, -1.4, 1.82), (0.4, 0.34, 0.1), subdiv=2, rot=(8, 0, 0))
# ---------- eyes + highlights ----------
for sx in (1, -1):
    blob("Eyes", (0.36 * sx, -1.28, 2.28), (0.15, 0.1, 0.17), subdiv=2)
    blob("Shine", (0.39 * sx, -1.37, 2.34), (0.05, 0.03, 0.05), subdiv=1)

# ---------- objects ----------
col = bpy.data.collections.get('Toy_RubberDuck')
if col:
    for o in list(col.objects):
        d = o.data; bpy.data.objects.remove(o, do_unlink=True)
        if d and d.users == 0: bpy.data.meshes.remove(d)
else:
    col = bpy.data.collections.new('Toy_RubberDuck'); bpy.context.scene.collection.children.link(col)

def lin(c):
    s = c / 255
    return ((s + 0.055) / 1.055) ** 2.4 if s > 0.04045 else s / 12.92

total = 0
for pname, bm in parts.items():
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.get(pname)
    if me: bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(pname)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = False
    mname = 'M_RubberDuck_' + pname
    mat = bpy.data.materials.get(mname) or bpy.data.materials.new(mname)
    mat.use_nodes = True
    bsdf = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    rgb = [lin(c) for c in COLORS[pname]]
    bsdf.inputs[0].default_value = (*rgb, 1.0)
    bsdf.inputs['Roughness'].default_value = 0.3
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
