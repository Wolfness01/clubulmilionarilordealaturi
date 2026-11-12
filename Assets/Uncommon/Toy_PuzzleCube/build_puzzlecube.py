# Rebuilds SM_Toy_Uncommon_PuzzleCube: generic 3x3 twisty puzzle cube (toy #6, Uncommon). No brand.
# Black body in three layers (top layer twisted a little so it reads as a puzzle), scrambled stickers.
# One object per colour (Body + 6 sticker colours) with plain materials: the Studio importer drops
# untextured colours, so each part's colour is set in Studio from COLORS, and mutations tint per part.
# Sized for the plot pods (3.8 x 3.7 top pad): ~2.3 studs cube.
# Run in Blender (Text Editor or MCP). Creates collection "Toy_PuzzleCube".
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Toy_PuzzleCube"
NAME = "SM_Toy_Uncommon_PuzzleCube"

COLORS = {
    "Body":    (22, 22, 26),     # black plastic
    "White":   (245, 245, 245),
    "Yellow":  (255, 210, 20),
    "Red":     (210, 30, 35),
    "Orange":  (255, 120, 15),
    "Blue":    (25, 85, 220),
    "Green":   (30, 170, 70),
}
STICKERS = ["White", "Yellow", "Red", "Orange", "Blue", "Green"]

EDGE = 2.3                 # cube edge length
N = 3
CELL = EDGE / N
LAYER_GAP = 0.03           # small groove between layers
STICKER = CELL * 0.8       # sticker size
ST_T = 0.04                # sticker thickness
TWIST = 18                 # top layer twist, degrees

rng = random.Random(6)
parts = {k: bmesh.new() for k in COLORS}

def merge(part, t):
    bm = parts[part]
    vm = {v: bm.verts.new(v.co) for v in t.verts}
    for f in t.faces:
        bm.faces.new([vm[v] for v in f.verts])
    t.free()

def box(part, c, s, rotz=0.0, bev=0.0):
    t = bmesh.new()
    bmesh.ops.create_cube(t, size=1.0)
    bmesh.ops.scale(t, vec=Vector(s), verts=t.verts)
    if bev > 0:
        bmesh.ops.bevel(t, geom=list(t.verts) + list(t.edges), offset=bev, segments=1, affect='EDGES', profile=0.5)
    bmesh.ops.translate(t, vec=Vector(c), verts=t.verts)
    if rotz:
        cz = c[2]
        bmesh.ops.rotate(t, cent=Vector((0, 0, cz)), matrix=Matrix.Rotation(math.radians(rotz), 4, 'Z'), verts=t.verts)
    merge(part, t)

half = EDGE / 2
for layer in range(N):
    z0 = layer * CELL
    zc = z0 + CELL / 2
    rz = TWIST if layer == N - 1 else 0.0
    # black layer body
    box("Body", (0, 0, zc), (EDGE, EDGE, CELL - LAYER_GAP), rotz=rz, bev=0.08)
    # side stickers: 3 per side on this layer
    for i in range(N):
        u = (i - 1) * CELL
        for (c, s) in (
            ((u, -half - ST_T / 2, zc), (STICKER, ST_T, STICKER)),   # front (-Y)
            ((u, half + ST_T / 2, zc), (STICKER, ST_T, STICKER)),    # back (+Y)
            ((-half - ST_T / 2, u, zc), (ST_T, STICKER, STICKER)),   # left (-X)
            ((half + ST_T / 2, u, zc), (ST_T, STICKER, STICKER)),    # right (+X)
        ):
            box(rng.choice(STICKERS), c, s, rotz=rz)
    # top stickers on the top layer
    if layer == N - 1:
        for i in range(N):
            for j in range(N):
                c = ((i - 1) * CELL, (j - 1) * CELL, EDGE - LAYER_GAP / 2 + ST_T / 2)
                box(rng.choice(STICKERS), c, (STICKER, STICKER, ST_T), rotz=rz)

# ---------- objects ----------
col = bpy.data.collections.get('Toy_PuzzleCube')
if col:
    for o in list(col.objects):
        d = o.data; bpy.data.objects.remove(o, do_unlink=True)
        if d and d.users == 0: bpy.data.meshes.remove(d)
else:
    col = bpy.data.collections.new('Toy_PuzzleCube'); bpy.context.scene.collection.children.link(col)

def lin(c):
    s = c / 255
    return ((s + 0.055) / 1.055) ** 2.4 if s > 0.04045 else s / 12.92

total = 0
for pname, bm in parts.items():
    if len(bm.faces) == 0:
        bm.free(); continue
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.get(pname)
    if me: bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(pname)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = False
    mname = 'M_PuzzleCube_' + pname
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
