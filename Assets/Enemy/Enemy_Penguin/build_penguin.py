# Rebuilds SK_Enemy_Penguin (one Evil Penguin; the Penguin Squad is 5 clones of it in Studio).
# Rigid R15 rig + Jaw (lower beak) + EyeGlow, one mesh per bone, palette texture.
# Run in Blender (Text Editor or MCP). Creates collection "Enemy_Penguin"; meshes prefixed "PG_".
import bpy, bmesh, math, os
from mathutils import Vector, Euler, Matrix

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Enemy_Penguin"
NAME = "Penguin"
PREFIX = "PG_"
SCALE = 1.0   # ~3.9 studs tall

PAL = [
    (30, 32, 46),    # 0 BODY navy-black
    (236, 236, 236), # 1 BELLY white
    (235, 125, 20),  # 2 ORANGE beak / feet
    (175, 22, 28),   # 3 RED bandana
    (255, 36, 24),   # 4 GLOW eyes (Neon in Studio)
    (85, 165, 228),  # 5 ICE dagger
    (12, 12, 16),    # 6 BLK eye holes / brows
    (60, 64, 80),    # 7 SHD tail / shading
]
BODY, BELLY, ORNG, RED, GLOW, ICE, BLK, SHD = range(8)
N = len(PAL)
SW = 8
W, H = N * SW, 8

S = []
def B(bone, c, s, col, rot=(0, 0, 0), bev=None): S.append((bone, c, s, col, rot, bev))

# ---------- LowerTorso: round bottom, belly, tail ----------
B('LowerTorso', (0, 0, 1.2), (1.8, 1.6, 0.9), BODY)
B('LowerTorso', (0, -0.8, 1.25), (1.3, 0.1, 0.75), BELLY, bev=0.03)
B('LowerTorso', (0, 0.9, 0.95), (0.6, 0.45, 0.22), SHD, (-25, 0, 0), 0.04)   # tail

# ---------- UpperTorso: chest, belly ----------
B('UpperTorso', (0, 0, 2.2), (1.9, 1.7, 1.3), BODY)
B('UpperTorso', (0, -0.85, 2.15), (1.4, 0.1, 1.15), BELLY, bev=0.03)

# ---------- Head: head, bandana, eye holes, brows, upper beak ----------
B('Head', (0, -0.1, 3.35), (1.5, 1.4, 1.1), BODY)
B('Head', (0, -0.1, 3.5), (1.58, 1.48, 0.32), RED, bev=0.04)               # bandit bandana
B('Head', (0.15, 0.7, 3.45), (0.3, 0.25, 0.3), RED, bev=0.04)              # knot
B('Head', (0.25, 0.85, 3.2), (0.18, 0.1, 0.45), RED, (0, 20, 0), 0)        # knot tails
B('Head', (0.05, 0.85, 3.15), (0.18, 0.1, 0.5), RED, (0, -15, 0), 0)
for sx in (1, -1):
    B('Head', (0.32 * sx, -0.84, 3.5), (0.34, 0.04, 0.18), BLK, bev=0)     # eye hole
    B('Head', (0.32 * sx, -0.87, 3.72), (0.42, 0.06, 0.09), BLK, (0, -22 * sx, 0), 0)  # angry brow
    B('Head', (0.15 * sx, -1.3, 3.04), (0.08, 0.06, 0.1), BELLY, bev=0)    # tiny fangs
B('Head', (0, -1.05, 3.15), (0.6, 0.6, 0.22), ORNG, bev=0.04)              # upper beak
for i, (y, h, tilt) in enumerate(((-0.45, 0.55, -10), (-0.05, 0.7, 15), (0.35, 0.55, 35))):  # punk crest
    B('Head', (0, y, 3.9 + h * 0.35), (0.22, 0.32, h), BODY, (tilt, 0, 0), 0.03)

# ---------- EyeGlow ----------
for sx in (1, -1):
    B('EyeGlow', (0.32 * sx, -0.87, 3.5), (0.24, 0.04, 0.11), GLOW, bev=0)

# ---------- Jaw: lower beak ----------
B('Jaw', (0, -1.0, 2.96), (0.5, 0.5, 0.15), ORNG, bev=0.03)

# ---------- Flippers / legs (left = +X) ----------
for side, sx in (('Left', 1), ('Right', -1)):
    B(side + 'UpperArm', (1.05 * sx, 0, 2.25), (0.25, 0.7, 0.8), BODY, (0, 10 * sx, 0), 0.05)
    B(side + 'LowerArm', (1.17 * sx, 0, 1.68), (0.22, 0.6, 0.55), BODY, (0, 8 * sx, 0), 0.05)
    B(side + 'Hand', (1.2 * sx, 0, 1.28), (0.2, 0.45, 0.3), BODY, bev=0.05)
    B(side + 'UpperLeg', (0.45 * sx, 0, 0.8), (0.45, 0.45, 0.45), BODY, bev=0.05)
    B(side + 'LowerLeg', (0.45 * sx, 0, 0.45), (0.32, 0.32, 0.36), ORNG, bev=0.04)
    B(side + 'Foot', (0.45 * sx, -0.25, 0.11), (0.6, 0.9, 0.22), ORNG, bev=0.04)
# icicle dagger in the right flipper, pointing forward
B('RightHand', (-1.2, -0.65, 1.25), (0.24, 1.0, 0.24), ICE, bev=0.03)
B('RightHand', (-1.2, -1.32, 1.25), (0.16, 0.45, 0.16), ICE, (0, 45, 0), 0)
B('RightHand', (-1.2, -0.15, 1.25), (0.42, 0.1, 0.42), SHD, bev=0)        # guard

# ---------- bones ----------
BONES = [
    ('Root', None, (0, 0, 0), (0, 0, 0.4)),
    ('HumanoidRootNode', 'Root', (0, 0, 1.0), (0, 0, 1.4)),
    ('LowerTorso', 'HumanoidRootNode', (0, 0, 1.0), (0, 0, 1.6)),
    ('UpperTorso', 'LowerTorso', (0, 0, 1.6), (0, 0, 2.85)),
    ('Head', 'UpperTorso', (0, -0.1, 2.85), (0, -0.1, 3.9)),
    ('Jaw', 'Head', (0, -0.75, 3.05), (0, -1.25, 2.95)),   # +X rotation opens the beak
    ('EyeGlow', 'Head', (0, -0.86, 3.5), (0, -1.1, 3.5)),
]
for side, sx in (('Left', 1), ('Right', -1)):
    BONES += [
        (side + 'UpperArm', 'UpperTorso', (1.0 * sx, 0, 2.6), (1.15 * sx, 0, 1.92)),
        (side + 'LowerArm', side + 'UpperArm', (1.15 * sx, 0, 1.92), (1.2 * sx, 0, 1.42)),
        (side + 'Hand', side + 'LowerArm', (1.2 * sx, 0, 1.42), (1.2 * sx, 0, 1.12)),
        (side + 'UpperLeg', 'LowerTorso', (0.45 * sx, 0, 1.0), (0.45 * sx, 0, 0.62)),
        (side + 'LowerLeg', side + 'UpperLeg', (0.45 * sx, 0, 0.62), (0.45 * sx, 0, 0.25)),
        (side + 'Foot', side + 'LowerLeg', (0.45 * sx, 0, 0.25), (0.45 * sx, 0, 0.02)),
    ]

# ---------- palette image + material ----------
os.makedirs(DIR, exist_ok=True)
png = os.path.join(DIR, 'T_' + NAME + '.png')
img = bpy.data.images.get('T_' + NAME)
if img: bpy.data.images.remove(img)
img = bpy.data.images.new('T_' + NAME, W, H)
px = []
for y in range(H):
    for x in range(W):
        c = PAL[x // SW]; px += [c[0] / 255, c[1] / 255, c[2] / 255, 1.0]
img.pixels = px
img.filepath_raw = png; img.file_format = 'PNG'; img.save()
img.filepath = png
mat = bpy.data.materials.get('M_' + NAME) or bpy.data.materials.new('M_' + NAME)
mat.use_nodes = True
nt = mat.node_tree
for n in list(nt.nodes):
    if n.type == 'TEX_IMAGE': nt.nodes.remove(n)
bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img; tex.interpolation = 'Closest'
nt.links.new(tex.outputs[0], bsdf.inputs[0])
bsdf.inputs['Roughness'].default_value = 0.8

# ---------- build ----------
col = bpy.data.collections.get('Enemy_' + NAME)
if col:
    for o in list(col.objects):
        d = o.data; bpy.data.objects.remove(o, do_unlink=True)
        if d and d.users == 0:
            (bpy.data.meshes if isinstance(d, bpy.types.Mesh) else bpy.data.armatures).remove(d)
else:
    col = bpy.data.collections.new('Enemy_' + NAME); bpy.context.scene.collection.children.link(col)
ad = bpy.data.armatures.get('SK_Enemy_' + NAME)
if ad: bpy.data.armatures.remove(ad)
ad = bpy.data.armatures.new('SK_Enemy_' + NAME)
arm = bpy.data.objects.new(PREFIX + 'SK_Enemy_' + NAME, ad); col.objects.link(arm)
cur = getattr(bpy.context, 'object', None)
if cur and cur.mode != 'OBJECT':
    bpy.ops.object.mode_set(mode='OBJECT')
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode='EDIT')
for n, p, h, t in BONES:
    e = ad.edit_bones.new(n); e.head = Vector(h) * SCALE; e.tail = Vector(t) * SCALE
    if p: e.parent = ad.edit_bones[p]; e.use_connect = False
bpy.ops.object.mode_set(mode='OBJECT')

parts = {}
for bone, c, s, colr, rot, bev in S:
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(s), verts=bm.verts)
    b = bev if bev is not None else min(0.12, min(s) * 0.12)
    if b and b > 0:
        bmesh.ops.bevel(bm, geom=list(bm.verts) + list(bm.edges), offset=b, segments=1, affect='EDGES', profile=0.5)
    m = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=Matrix.Scale(SCALE, 4) @ Matrix.Translation(Vector(c)) @ m, verts=bm.verts)
    parts.setdefault(bone, []).append((bm, colr))
for bone, lst in parts.items():
    me = bpy.data.meshes.new(PREFIX + bone)
    out = bmesh.new(); uvl = out.loops.layers.uv.new('UVMap')
    for bm, colr in lst:
        vm = {v: out.verts.new(v.co) for v in bm.verts}
        for f in bm.faces:
            nf = out.faces.new([vm[v] for v in f.verts])
            for l in nf.loops: l[uvl].uv = ((colr + 0.5) / N, 0.5)
        bm.free()
    bmesh.ops.recalc_face_normals(out, faces=out.faces)
    out.to_mesh(me); out.free()
    me.materials.append(mat)
    ob = bpy.data.objects.new(PREFIX + bone, me); col.objects.link(ob); ob.parent = arm
    vg = ob.vertex_groups.new(name=bone); vg.add(list(range(len(me.vertices))), 1.0, 'REPLACE')
    md = ob.modifiers.new('Armature', 'ARMATURE'); md.object = arm
print(NAME, 'built:', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in col.objects if o.type == 'MESH'), 'tris')
