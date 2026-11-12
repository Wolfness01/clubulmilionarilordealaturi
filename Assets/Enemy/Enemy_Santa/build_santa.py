# Rebuilds SK_Enemy_Santa (Evil Santa boss, Plot 12): rigid R15 rig + Jaw + EyeGlow,
# one mesh per bone, palette texture. Run in Blender (Text Editor or MCP).
# Creates collection "Enemy_Santa"; meshes are prefixed "SA_" (strip on export).
import bpy, bmesh, math, os
from mathutils import Vector, Euler, Matrix

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Enemy_Santa"
NAME = "Santa"
PREFIX = "SA_"
SCALE = 3.0   # whole model (boxes, bevels, bones); 1.0 = ~10.4 studs tall, 3.0 = ~31 studs

# ---------- palette (darker/saturated for Roblox lighting) ----------
PAL = [
    (160, 18, 26),   # 0 RED suit
    (95, 10, 16),    # 1 DRED torn patches / shading
    (236, 234, 228), # 2 WHT fur, beard
    (24, 22, 26),    # 3 BLK belt, boots, gloves, mouth
    (215, 160, 30),  # 4 GLD buckle, knuckles, gold tooth
    (200, 130, 100), # 5 SKN face
    (255, 36, 24),   # 6 GLOW eyes (Neon in Studio)
    (125, 82, 42),   # 7 SACK burlap
    (35, 120, 55),   # 8 GRN present
]
RED, DRED, WHT, BLK, GLD, SKN, GLOW, SACK, GRN = range(9)
N = len(PAL)
SW = 8
W, H = N * SW, 8

S = []
def B(bone, c, s, col, rot=(0, 0, 0), bev=None): S.append((bone, c, s, col, rot, bev))

# ---------- LowerTorso: belly bottom, coat hem, belt ----------
B('LowerTorso', (0, -0.1, 3.25), (3.4, 2.8, 1.3), RED)
B('LowerTorso', (0, -0.1, 2.75), (3.6, 3.0, 0.4), WHT, bev=0.08)        # coat hem fur
B('LowerTorso', (0, -0.1, 3.75), (3.5, 2.9, 0.45), BLK, bev=0.05)       # belt
B('LowerTorso', (0, -1.58, 3.75), (0.95, 0.14, 0.7), GLD, bev=0.04)     # buckle
B('LowerTorso', (0, -1.66, 3.75), (0.45, 0.05, 0.32), BLK, bev=0)       # buckle hole
B('LowerTorso', (-1.0, -1.52, 3.15), (0.7, 0.06, 0.5), DRED, (0, 15, 0), 0)  # torn patch

# ---------- UpperTorso: belly, chest, fur strip, sack ----------
B('UpperTorso', (0, -0.1, 4.9), (3.6, 3.0, 2.0), RED)
B('UpperTorso', (0, 0.0, 6.25), (3.4, 2.6, 1.0), RED)
B('UpperTorso', (0, -1.62, 4.95), (0.5, 0.1, 2.1), WHT, bev=0.03)       # front fur strip
B('UpperTorso', (1.05, -1.62, 4.55), (0.8, 0.06, 0.55), DRED, (0, -20, 0), 0)  # torn patch
for i, z in enumerate((4.2, 4.5, 4.8)):                                   # stitched scar
    B('UpperTorso', (-1.05, -1.62, z), (0.5, 0.06, 0.08), BLK, (0, 10, 0), 0)
B('UpperTorso', (-1.05, -1.64, 4.5), (0.08, 0.06, 0.8), BLK, bev=0)
B('UpperTorso', (0, 2.0, 5.4), (2.6, 1.8, 3.0), SACK, (10, 0, 0))       # sack
B('UpperTorso', (0, 1.85, 7.05), (0.8, 0.8, 0.5), SACK, bev=0.06)       # sack knot
B('UpperTorso', (-0.75, 1.9, 7.1), (0.9, 0.9, 0.9), GRN, (10, 20, -15))  # stolen presents
B('UpperTorso', (-0.75, 1.9, 7.1), (0.95, 0.2, 0.95), GLD, (10, 20, -15), 0)
B('UpperTorso', (0.75, 2.15, 7.0), (0.8, 0.8, 0.8), GLD, (-10, -15, 20))
B('UpperTorso', (0.75, 2.15, 7.0), (0.85, 0.85, 0.18), RED, (-10, -15, 20), 0)

# ---------- Head: face, beard top, mustache, brows, mouth, hat ----------
B('Head', (0, -0.4, 7.6), (2.0, 1.9, 1.7), SKN)
B('Head', (0, -1.45, 7.6), (0.5, 0.4, 0.42), SKN, bev=0.06)             # nose
for sx in (1, -1):
    B('Head', (0.48 * sx, -1.36, 7.92), (0.56, 0.06, 0.34), BLK, bev=0)  # eye socket
    B('Head', (0.52 * sx, -1.42, 8.22), (0.85, 0.28, 0.26), WHT, (0, -22 * sx, 0), 0.04)  # angry brow
    B('Head', (0.48 * sx, -1.55, 7.3), (0.95, 0.38, 0.32), WHT, (0, 18 * sx, 0), 0.06)   # mustache
    B('Head', (1.08 * sx, -0.65, 7.1), (0.4, 1.5, 1.3), WHT, bev=0.06)  # cheek beard
B('Head', (0, -1.25, 7.0), (2.2, 0.6, 0.5), WHT, bev=0.06)              # beard top band
B('Head', (0, -1.56, 6.92), (1.0, 0.12, 0.36), BLK, bev=0)              # mouth
for i, x in enumerate((-0.33, -0.11, 0.11, 0.33)):                       # upper teeth (one gold)
    B('Head', (x, -1.63, 7.02), (0.15, 0.08, 0.16), GLD if i == 2 else WHT, bev=0)
B('Head', (0, -0.4, 8.6), (2.3, 2.2, 0.45), WHT, bev=0.08)              # hat brim
B('Head', (0, -0.3, 9.15), (1.8, 1.8, 0.7), RED)
B('Head', (0.1, 0.0, 9.65), (1.3, 1.3, 0.6), RED, (-15, 0, 8))
B('Head', (0.2, 0.55, 9.95), (0.8, 0.9, 0.55), RED, (-35, 0, 10))       # hat tip flops back
B('Head', (0.25, 1.05, 9.85), (0.6, 0.6, 0.6), WHT, bev=0.1)            # pompom

# ---------- EyeGlow ----------
for sx in (1, -1):
    B('EyeGlow', (0.48 * sx, -1.4, 7.92), (0.42, 0.08, 0.22), GLOW, bev=0)

# ---------- Jaw: lower beard + lower teeth ----------
B('Jaw', (0, -1.2, 6.25), (2.4, 1.0, 1.1), WHT)
B('Jaw', (0, -1.3, 5.3), (1.9, 0.85, 1.0), WHT)
B('Jaw', (0, -1.35, 4.5), (1.2, 0.7, 0.7), WHT, bev=0.07)
B('Jaw', (0, -1.38, 3.95), (0.6, 0.55, 0.45), WHT, bev=0.06)             # beard tip
for x in (-0.25, 0.0, 0.25):
    B('Jaw', (x, -1.64, 6.82), (0.14, 0.08, 0.14), WHT, bev=0)

# ---------- Arms / legs (left = +X) ----------
for side, sx in (('Left', 1), ('Right', -1)):
    B(side + 'UpperArm', (2.35 * sx, 0, 5.75), (1.3, 1.3, 1.9), RED)
    B(side + 'LowerArm', (2.4 * sx, -0.05, 4.05), (1.2, 1.2, 1.6), RED)
    B(side + 'LowerArm', (2.4 * sx, -0.05, 3.3), (1.4, 1.4, 0.42), WHT, bev=0.08)  # cuff
    B(side + 'Hand', (2.4 * sx, -0.1, 2.6), (1.2, 1.25, 1.0), BLK)                # glove
    B(side + 'Hand', (2.4 * sx, -0.75, 2.75), (1.05, 0.2, 0.32), GLD, bev=0.03)   # knuckle duster
    for dx in (-0.35, 0, 0.35):
        B(side + 'Hand', (2.4 * sx + dx, -0.93, 2.75), (0.14, 0.22, 0.14), GLD, (45, 0, 0), 0)  # spikes
    B(side + 'UpperLeg', (0.95 * sx, 0, 2.3), (1.4, 1.4, 1.3), RED)
    B(side + 'LowerLeg', (0.95 * sx, 0, 1.1), (1.3, 1.3, 1.1), BLK)               # boot shaft
    B(side + 'LowerLeg', (0.95 * sx, 0, 1.55), (1.45, 1.45, 0.35), WHT, bev=0.07) # boot cuff
    B(side + 'LowerLeg', (0.95 * sx, -0.67, 1.1), (0.42, 0.1, 0.32), GLD, bev=0.03)  # boot buckle
    B(side + 'Foot', (0.95 * sx, -0.3, 0.3), (1.45, 2.0, 0.6), BLK)

# ---------- bones ----------
BONES = [
    ('Root', None, (0, 0, 0), (0, 0, 0.6)),
    ('HumanoidRootNode', 'Root', (0, 0, 3.0), (0, 0, 3.6)),
    ('LowerTorso', 'HumanoidRootNode', (0, 0, 3.0), (0, 0, 4.0)),
    ('UpperTorso', 'LowerTorso', (0, 0, 4.0), (0, 0, 6.8)),
    ('Head', 'UpperTorso', (0, -0.3, 6.7), (0, -0.3, 8.6)),
    ('Jaw', 'Head', (0, -0.6, 7.0), (0, -1.6, 6.6)),     # +X rotation opens the jaw
    ('EyeGlow', 'Head', (0, -1.38, 7.92), (0, -1.8, 7.92)),
]
for side, sx in (('Left', 1), ('Right', -1)):
    BONES += [
        (side + 'UpperArm', 'UpperTorso', (2.35 * sx, 0, 6.6), (2.38 * sx, 0, 4.8)),
        (side + 'LowerArm', side + 'UpperArm', (2.38 * sx, 0, 4.8), (2.4 * sx, 0, 3.1)),
        (side + 'Hand', side + 'LowerArm', (2.4 * sx, 0, 3.1), (2.4 * sx, 0, 2.1)),
        (side + 'UpperLeg', 'LowerTorso', (0.95 * sx, 0, 3.0), (0.95 * sx, 0, 1.65)),
        (side + 'LowerLeg', side + 'UpperLeg', (0.95 * sx, 0, 1.65), (0.95 * sx, 0, 0.6)),
        (side + 'Foot', side + 'LowerLeg', (0.95 * sx, 0, 0.6), (0.95 * sx, 0, 0.05)),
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
