# SM_Equip_IceSkate: default equipment (Ice Skates). ONE symmetric skate, worn twice in Studio
# (an Accessory per foot, Handle attachment named LeftFootAttachment / RightFootAttachment).
# Fitted to the default R15 rig: foot 1.0 x 0.31 x 1.0, lower leg 1.0 x 1.3 x 0.97 studs.
# Origin at the bottom centre of the blade. The FOOT SOLE sits SOLE_Z studs above the origin:
# that is where the R15 *FootAttachment goes (blade hangs below the foot; raise HipHeight by
# BLADE_DROP while skates are worn so the blade stands on the ground instead of sinking into it).
# Faces Blender -Y (forward in Studio). Palette texture (T_IceSkate.png) keeps the colours on import.
import bpy, bmesh, math, os
from mathutils import Vector, Euler, Matrix

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Equip_IceSkates"
NAME = "SM_Equip_IceSkate"
COLLECTION = "Equip_IceSkates"

PAL = [
    (238, 240, 246),  # 0 BOOT white leather
    (255, 255, 255),  # 1 FUR fluffy cuff
    (95, 170, 230),   # 2 TRIM ice blue
    (200, 30, 40),    # 3 LACE candy red
    (45, 50, 62),     # 4 SOLE dark
    (110, 116, 128),  # 5 HOLDER grey
    (196, 206, 218),  # 6 STEEL blade
]
BOOT, FUR, TRIM, LACE, SOLE, HOLDER, STEEL = range(len(PAL))
N = len(PAL)
SW = 8

BLADE_DROP = 0.45          # blade + holders below the foot sole
SOLE_Z = BLADE_DROP        # foot sole height above the origin (blade bottom = 0)

S = []
def B(c, s, col, rot=(0, 0, 0), bev=None):
    """Box in foot space: z = 0 is the foot sole, -y is forward."""
    S.append(("box", (c[0], c[1], c[2] + SOLE_Z), s, col, rot, bev))

P_LIST = []
def P(pts_yz, x0, x1, col):
    """Side profile (list of (y, z) in foot space, counter-clockwise) extruded across x0..x1."""
    P_LIST.append(([(y, z + SOLE_Z) for y, z in pts_yz], x0, x1, col))

# boot shell around the foot (toe forward, heel back)
B((0, 0.02, 0.2), (1.14, 1.18, 0.4), BOOT, bev=0.1)
P([(-0.56, 0.0), (-0.88, 0.0), (-0.9, 0.14), (-0.74, 0.32), (-0.56, 0.4)], -0.55, 0.55, BOOT)  # sloped toe
P([(-0.62, 0.36), (-0.8, 0.27), (-0.83, 0.31), (-0.65, 0.41)], -0.5, 0.5, TRIM)                # toe trim
# shaft around the lower leg
B((0, 0.04, 0.8), (1.14, 1.12, 0.78), BOOT, bev=0.1)
B((0, 0.04, 0.43), (1.16, 1.14, 0.08), TRIM, bev=0.02)              # ankle stripe
# fluffy cuff on top
B((0, 0.04, 1.27), (1.26, 1.24, 0.24), FUR, bev=0.1)
for sx in (1, -1):
    B((0.5 * sx, 0.04, 1.3), (0.16, 1.18, 0.2), FUR, bev=0.06)      # puffy sides
# tongue + laces on the front
B((0, -0.58, 0.82), (0.56, 0.1, 0.66), BOOT, bev=0.03)
for z in (0.55, 0.75, 0.95):
    B((0, -0.64, z), (0.5, 0.05, 0.06), LACE, (0, 0, 0), 0)
    for sx in (1, -1):
        B((0.2 * sx, -0.64, z + 0.05), (0.07, 0.05, 0.07), TRIM, bev=0)  # eyelets
B((0, -0.66, 1.08), (0.22, 0.05, 0.1), LACE, bev=0.02)              # small bow knot
for sx in (1, -1):
    B((0.1 * sx, -0.67, 1.0), (0.06, 0.04, 0.18), LACE, (0, 25 * sx, 0), 0)  # bow tails
# heel + sole
B((0, 0.38, -0.05), (0.9, 0.36, 0.12), SOLE, bev=0.03)              # heel block
B((0, -0.14, -0.03), (1.12, 1.44, 0.07), SOLE, bev=0.02)            # sole plate (under the toe too)
# blade holders
for y in (-0.5, 0.36):
    B((0, y, -0.2), (0.2, 0.24, 0.28), HOLDER, bev=0.03)
# blade: one profile, long runner with a curled toe
P([(0.72, -0.45), (-0.82, -0.45), (-0.97, -0.38), (-1.04, -0.25), (-1.0, -0.12), (-0.91, -0.1),
   (-0.92, -0.22), (-0.86, -0.31), (0.72, -0.31)], -0.05, 0.05, STEEL)

# ---------- palette image + material ----------
os.makedirs(DIR, exist_ok=True)
png = os.path.join(DIR, "T_IceSkate.png")
img = bpy.data.images.get("T_IceSkate")
if img:
    bpy.data.images.remove(img)
img = bpy.data.images.new("T_IceSkate", N * SW, 8)
px = []
for y in range(8):
    for x in range(N * SW):
        c = PAL[x // SW]
        px += [c[0] / 255, c[1] / 255, c[2] / 255, 1.0]
img.pixels = px
img.filepath_raw = png
img.file_format = 'PNG'
img.save()
img.filepath = png
mat = bpy.data.materials.get("M_IceSkate") or bpy.data.materials.new("M_IceSkate")
mat.use_nodes = True
nt = mat.node_tree
for n in list(nt.nodes):
    if n.type == 'TEX_IMAGE':
        nt.nodes.remove(n)
bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
tex = nt.nodes.new('ShaderNodeTexImage')
tex.image = img
tex.interpolation = 'Closest'
nt.links.new(tex.outputs[0], bsdf.inputs[0])
bsdf.inputs['Roughness'].default_value = 0.6

# ---------- build one mesh ----------
col = bpy.data.collections.get(COLLECTION)
if col:
    for o in list(col.objects):
        d = o.data
        bpy.data.objects.remove(o, do_unlink=True)
        if d and d.users == 0:
            bpy.data.meshes.remove(d)
else:
    col = bpy.data.collections.new(COLLECTION)
    bpy.context.scene.collection.children.link(col)

out = bmesh.new()
uvl = out.loops.layers.uv.new('UVMap')
for pts, x0, x1, colr in P_LIST:
    a = [out.verts.new((x0, y, z)) for y, z in pts]
    b = [out.verts.new((x1, y, z)) for y, z in pts]
    faces = [out.faces.new(a), out.faces.new(list(reversed(b)))]
    n = len(a)
    for i in range(n):
        faces.append(out.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])))
    for f in faces:
        for l in f.loops:
            l[uvl].uv = ((colr + 0.5) / N, 0.5)
for _, c, s, colr, rot, bev in S:
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(s), verts=bm.verts)
    b = bev if bev is not None else min(0.08, min(s) * 0.15)
    if b and b > 0:
        bmesh.ops.bevel(bm, geom=list(bm.verts) + list(bm.edges), offset=min(b, min(s) * 0.45), segments=1, affect='EDGES', profile=0.5)
    m = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=Matrix.Translation(Vector(c)) @ m, verts=bm.verts)
    vm = {v: out.verts.new(v.co) for v in bm.verts}
    for f in bm.faces:
        nf = out.faces.new([vm[v] for v in f.verts])
        for l in nf.loops:
            l[uvl].uv = ((colr + 0.5) / N, 0.5)
    bm.free()
# drop to the ground: lowest point (blade bottom) at z = 0
minz = min(v.co.z for v in out.verts)
for v in out.verts:
    v.co.z -= minz
bmesh.ops.recalc_face_normals(out, faces=out.faces)
bmesh.ops.triangulate(out, faces=[f for f in out.faces if len(f.verts) > 4])
me = bpy.data.meshes.get(NAME)
if me:
    bpy.data.meshes.remove(me)
me = bpy.data.meshes.new(NAME)
out.to_mesh(me)
out.free()
me.materials.append(mat)
ob = bpy.data.objects.new(NAME, me)
col.objects.link(ob)
tris = sum(len(p.vertices) - 2 for p in me.polygons)
xs = [v.co.x for v in me.vertices]; ys = [v.co.y for v in me.vertices]; zs = [v.co.z for v in me.vertices]
print(NAME, "built:", tris, "tris, size", round(max(xs) - min(xs), 2), round(max(ys) - min(ys), 2), round(max(zs) - min(zs), 2),
      "| foot sole at z =", round(SOLE_Z - minz + (SOLE_Z - SOLE_Z), 3), "(minz shift", round(minz, 3), ")")
