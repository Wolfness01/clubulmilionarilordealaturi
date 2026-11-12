# Rebuilds SM_Toy_Uncommon_YoYo: classic yo-yo standing on its edge with the string and finger loop
# going up (toy #4, Uncommon). Disc faces Blender -Y (toward the player in Studio).
# One object per colour (Body, Trim, Hub, String) with plain materials: the Studio importer drops
# untextured colours, so each part's colour is set in Studio from COLORS, and mutations tint per part.
# Sized for the plot pods (3.8 x 3.7 top pad): ~2.4 x 1.3 footprint, ~3.8 tall with the string.
# Run in Blender (Text Editor or MCP). Creates collection "Toy_YoYo".
import bpy, bmesh, math, os
from mathutils import Vector, Matrix

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Toy_YoYo"
NAME = "SM_Toy_Uncommon_YoYo"

COLORS = {
    "Body":   (135, 55, 215),   # purple halves (not red/blue/yellow/green: those are taken or clash with mutations)
    "Trim":   (245, 245, 245),  # white rings
    "Hub":    (190, 195, 205),  # silver caps + axle
    "String": (240, 235, 220),  # off-white string
}

R = 1.2            # disc radius
HALF_T = 0.5       # thickness of each half
GAP = 0.2          # gap between halves (the string winds here)
CZ = R             # disc centre height (edge touches the pad)

parts = {k: bmesh.new() for k in COLORS}

def merge(part, t):
    bm = parts[part]
    vm = {v: bm.verts.new(v.co) for v in t.verts}
    for f in t.faces:
        bm.faces.new([vm[v] for v in f.verts])
    t.free()

def disc_y(part, y, r1, r2, depth, segs=24):
    """Cylinder/cone with its axis along Y, centred at (0, y, CZ). r1 = -Y side radius, r2 = +Y side."""
    t = bmesh.new()
    bmesh.ops.create_cone(t, cap_ends=True, cap_tris=False, segments=segs, radius1=r1, radius2=r2, depth=depth)
    # create_cone runs along Z with radius1 at -Z; rotate so -Z -> -Y
    bmesh.ops.rotate(t, cent=Vector((0, 0, 0)), matrix=Matrix.Rotation(math.radians(-90), 4, 'X'), verts=t.verts)
    bmesh.ops.translate(t, vec=Vector((0, y, CZ)), verts=t.verts)
    merge(part, t)

def torus_y(part, c, R_major, r_minor, seg=14, ring=6):
    """Torus lying in the XZ plane (hole along Y): the finger loop."""
    t = bmesh.new()
    rows = []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        row = []
        for j in range(ring):
            b = 2 * math.pi * j / ring
            rr = R_major + r_minor * math.cos(b)
            row.append(t.verts.new((c[0] + rr * math.cos(a), c[1] + r_minor * math.sin(b), c[2] + rr * math.sin(a))))
        rows.append(row)
    for i in range(seg):
        for j in range(ring):
            a, b = rows[i][j], rows[(i + 1) % seg][j]
            cc, d = rows[(i + 1) % seg][(j + 1) % ring], rows[i][(j + 1) % ring]
            t.faces.new((a, b, cc, d))
    merge(part, t)

def box(part, c, s):
    t = bmesh.new()
    bmesh.ops.create_cube(t, size=1.0)
    bmesh.ops.scale(t, vec=Vector(s), verts=t.verts)
    bmesh.ops.translate(t, vec=Vector(c), verts=t.verts)
    merge(part, t)

off = GAP / 2 + HALF_T / 2
# ---------- the two halves (slightly domed: wider at the gap, narrower on the outside) ----------
disc_y("Body", -off, R * 0.88, R, HALF_T)      # front half: outer (-Y) side smaller
disc_y("Body", off, R, R * 0.88, HALF_T)       # back half: outer (+Y) side smaller
# ---------- white rings + silver hub caps on both faces ----------
face = GAP / 2 + HALF_T
for sgn in (-1, 1):
    disc_y("Trim", sgn * (face + 0.01), R * 0.78, R * 0.78, 0.04)
    disc_y("Body", sgn * (face + 0.025), R * 0.62, R * 0.62, 0.04)     # purple centre so the white reads as a ring
    disc_y("Hub", sgn * (face + 0.05), 0.34, 0.3, 0.08, segs=16)
# ---------- axle in the gap ----------
disc_y("Hub", 0, 0.2, 0.2, GAP + 0.02, segs=12)
# ---------- string straight up from the axle, finger loop at the top ----------
STR_TOP = CZ + R + 1.15
box("String", (0, 0, (CZ + STR_TOP) / 2), (0.11, 0.11, STR_TOP - CZ))
torus_y("String", (0, 0, STR_TOP + 0.27), 0.27, 0.075)

# ---------- objects ----------
col = bpy.data.collections.get('Toy_YoYo')
if col:
    for o in list(col.objects):
        d = o.data; bpy.data.objects.remove(o, do_unlink=True)
        if d and d.users == 0: bpy.data.meshes.remove(d)
else:
    col = bpy.data.collections.new('Toy_YoYo'); bpy.context.scene.collection.children.link(col)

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
    mname = 'M_YoYo_' + pname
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
