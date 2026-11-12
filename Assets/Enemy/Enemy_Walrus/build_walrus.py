# Rebuilds SK_Enemy_Walrus: giant evil walrus brute (upright, blubbery, huge iced tusks).
# Rigid R15 rig + Jaw (chin) + EyeGlow, one mesh per bone, palette texture.
# Run in Blender (Text Editor or MCP). Creates collection "Enemy_Walrus"; meshes prefixed "WA_".
import bpy, bmesh, math, os
from mathutils import Vector, Euler, Matrix

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Enemy_Walrus"
NAME = "Walrus"
PREFIX = "WA_"
SCALE = 2.0   # whole model; 1.0 = ~8 studs, 2.0 = ~16 studs (giant)

PAL = [
    (122, 76, 54),   # 0 SKIN brown
    (80, 48, 34),    # 1 DSKN dark brown (flippers, folds, brows)
    (168, 118, 86),  # 2 BELLY / muzzle pads
    (226, 210, 172), # 3 WHSK whiskers
    (238, 230, 205), # 4 TUSK ivory
    (18, 16, 18),    # 5 BLK nostrils, mouth, sockets, claws
    (255, 34, 24),   # 6 GLOW eyes (Neon in Studio)
    (88, 168, 228),  # 7 ICE
    (190, 225, 245), # 8 FROST pale ice
]
SKIN, DSKN, BELLY, WHSK, TUSK, BLK, GLOW, ICE, FROST = range(9)
N = len(PAL)
SW = 8
W, H = N * SW, 8

S = []
def B(bone, c, s, col, rot=(0, 0, 0), bev=None): S.append((bone, c, s, col, rot, bev))

# ---------- LowerTorso: huge belly ----------
B('LowerTorso', (0, 0, 3.1), (3.8, 3.4, 1.7), SKIN)
B('LowerTorso', (0, -1.72, 3.1), (2.8, 0.12, 1.35), BELLY, bev=0.04)
B('LowerTorso', (0, -1.79, 3.62), (2.9, 0.06, 0.1), DSKN, bev=0)               # belly fold
B('LowerTorso', (0, 1.75, 2.9), (1.4, 0.3, 0.9), DSKN, (20, 0, 0), 0.06)        # stubby tail

# ---------- UpperTorso: chest, neck fat, folds, scars, ice crust on the back ----------
B('UpperTorso', (0, 0, 5.05), (4.0, 3.5, 2.6), SKIN)
B('UpperTorso', (0, 0.1, 6.45), (3.4, 3.0, 1.0), SKIN)                          # neck fat roll
B('UpperTorso', (0, -1.78, 4.85), (2.9, 0.12, 2.0), BELLY, bev=0.04)
for z in (4.2, 5.25):
    B('UpperTorso', (0, -1.85, z), (3.0, 0.06, 0.1), DSKN, bev=0)               # chest folds
B('UpperTorso', (1.05, -1.86, 5.0), (0.12, 0.06, 1.4), DSKN, (0, -35, 0), 0)    # scars
B('UpperTorso', (1.35, -1.86, 4.85), (0.12, 0.06, 1.1), DSKN, (0, -35, 0), 0)
# irregular ice crust on the back and shoulders
for x, y, z, sx_, sy_, sz_, rx, rz in ((-0.9, 1.75, 5.9, 1.3, 0.35, 1.0, 0, 8), (0.7, 1.78, 5.3, 1.1, 0.4, 1.2, 0, -10),
                                        (0.2, 1.72, 4.5, 0.9, 0.3, 0.7, 0, 15), (-1.2, 1.6, 4.6, 0.7, 0.3, 0.8, 0, -5),
                                        (-0.6, 1.2, 6.95, 1.2, 1.0, 0.3, 8, 10), (0.9, 1.0, 6.95, 1.0, 1.1, 0.28, -6, -12),
                                        (1.4, 1.75, 6.3, 0.6, 0.3, 0.7, 0, 20)):
    B('UpperTorso', (x, y, z), (sx_, sy_, sz_), ICE, (rx, 0, rz), 0.06)
for x, z, h, tx, tz in ((-0.9, 7.25, 0.9, 15, -10), (0.0, 7.4, 1.3, 25, 5), (0.85, 7.2, 0.8, 18, 12),
                         (-1.2, 5.9, 0.7, 70, 0), (0.6, 6.2, 0.9, 75, 8), (1.3, 5.2, 0.6, 72, -6)):
    B('UpperTorso', (x, 1.85 if z < 7 else 1.3, z), (0.35, 0.35, h), FROST, (tx, 0, tz), 0.04)  # ice shards

# ---------- Head: head, muzzle pads, whiskers, nostrils, eyes, brows, scar, tusks ----------
B('Head', (0, -0.9, 7.15), (3.1, 2.3, 1.9), SKIN)
B('Head', (0, -0.6, 8.2), (2.5, 1.7, 0.4), SKIN)                               # rounded crown
B('Head', (0, -1.95, 6.15), (1.0, 0.6, 0.22), BLK, bev=0)                       # mouth (shows when chin drops)
for sx in (1, -1):
    B('Head', (0.65 * sx, -2.15, 6.55), (1.35, 1.0, 1.15), BELLY)               # puffy muzzle pad
    B('Head', (0.3 * sx, -2.67, 7.06), (0.18, 0.05, 0.13), BLK, bev=0)          # nostril
    for r in range(3):                                                          # bristly whiskers
        for k in range(5):
            x = (0.16 + 0.25 * k) * sx
            z = 6.85 - 0.25 * r
            B('Head', (x, -2.78, z), (0.07, 0.3, 0.07), WHSK, (0, 0, -10 * sx * (k - 2)), 0)
    B('Head', (0.9 * sx, -2.05, 7.6), (0.44, 0.06, 0.3), BLK, bev=0)           # eye socket
    B('Head', (0.92 * sx, -2.08, 7.93), (0.8, 0.16, 0.2), DSKN, (0, -22 * sx, 0), 0)  # angry brow
    # tusks: two segments curving slightly back toward the belly, with icicles
    B('Head', (0.62 * sx, -2.45, 5.45), (0.4, 0.4, 1.5), TUSK, (8, 0, 4 * sx), 0.05)
    B('Head', (0.66 * sx, -2.28, 4.2), (0.34, 0.34, 1.3), TUSK, (-10, 0, 2 * sx), 0.05)
    B('Head', (0.67 * sx, -2.15, 3.5), (0.22, 0.22, 0.3), TUSK, (-20, 0, 0), 0.03)   # tip
    B('Head', (0.62 * sx, -2.68, 5.2), (0.1, 0.1, 0.45), FROST, bev=0)          # icicles
    B('Head', (0.7 * sx, -2.48, 4.35), (0.09, 0.09, 0.35), FROST, bev=0)
B('Head', (0.9, -2.09, 7.6), (0.08, 0.04, 0.95), DSKN, (0, 28, 0), 0)            # scar over the left eye

# ---------- EyeGlow ----------
for sx in (1, -1):
    B('EyeGlow', (0.9 * sx, -2.09, 7.6), (0.3, 0.05, 0.18), GLOW, bev=0)

# ---------- Jaw: chin between the tusks ----------
B('Jaw', (0, -1.95, 5.85), (1.15, 0.9, 0.42), BELLY, bev=0.06)

# ---------- Front flippers (arms) and hind flippers (legs), left = +X ----------
for side, sx in (('Left', 1), ('Right', -1)):
    B(side + 'UpperArm', (2.25 * sx, 0, 5.25), (1.3, 1.4, 1.6), SKIN)
    B(side + 'LowerArm', (2.35 * sx, -0.05, 4.0), (1.15, 1.2, 1.2), SKIN)
    B(side + 'Hand', (2.5 * sx, -0.2, 2.75), (0.5, 2.0, 1.8), DSKN, (0, 12 * sx, 0), 0.1)  # broad paddle flipper
    for dz in (-0.5, 0.0, 0.5):
        B(side + 'Hand', (2.45 * sx, -1.25, 2.7 + dz), (0.16, 0.26, 0.16), BLK, bev=0)    # claws
    B(side + 'UpperLeg', (1.0 * sx, 0, 2.05), (1.4, 1.5, 1.1), SKIN)
    B(side + 'LowerLeg', (1.0 * sx, 0, 1.0), (1.2, 1.3, 1.0), SKIN)
    B(side + 'Foot', (1.15 * sx, -0.45, 0.18), (1.7, 2.3, 0.36), DSKN, (0, 0, -15 * sx), 0.06)  # hind flipper
    for k in (-0.5, 0.0, 0.5):
        r = math.radians(-15 * sx)
        fx, fy = 1.15 * sx + k * math.cos(r) - (-1.25) * math.sin(r), -0.45 + k * math.sin(r) + (-1.25) * math.cos(r)
        B(side + 'Foot', (fx, fy, 0.2), (0.16, 0.25, 0.16), BLK, bev=0)          # toe claws

# ---------- bones ----------
BONES = [
    ('Root', None, (0, 0, 0), (0, 0, 0.6)),
    ('HumanoidRootNode', 'Root', (0, 0, 2.6), (0, 0, 3.2)),
    ('LowerTorso', 'HumanoidRootNode', (0, 0, 2.6), (0, 0, 3.9)),
    ('UpperTorso', 'LowerTorso', (0, 0, 3.9), (0, 0, 6.9)),
    ('Head', 'UpperTorso', (0, -0.4, 6.4), (0, -0.9, 8.0)),
    ('Jaw', 'Head', (0, -1.5, 6.15), (0, -2.4, 5.8)),     # +X rotation drops the chin
    ('EyeGlow', 'Head', (0, -2.08, 7.6), (0, -2.45, 7.6)),
]
for side, sx in (('Left', 1), ('Right', -1)):
    BONES += [
        (side + 'UpperArm', 'UpperTorso', (2.2 * sx, 0, 6.0), (2.3 * sx, 0, 4.5)),
        (side + 'LowerArm', side + 'UpperArm', (2.3 * sx, 0, 4.5), (2.4 * sx, 0, 3.5)),
        (side + 'Hand', side + 'LowerArm', (2.4 * sx, 0, 3.5), (2.42 * sx, 0, 2.2)),
        (side + 'UpperLeg', 'LowerTorso', (1.0 * sx, 0, 2.6), (1.0 * sx, 0, 1.5)),
        (side + 'LowerLeg', side + 'UpperLeg', (1.0 * sx, 0, 1.5), (1.0 * sx, 0, 0.45)),
        (side + 'Foot', side + 'LowerLeg', (1.0 * sx, 0, 0.45), (1.0 * sx, 0, 0.02)),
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
        dd = o.data; bpy.data.objects.remove(o, do_unlink=True)
        if dd and dd.users == 0:
            (bpy.data.meshes if isinstance(dd, bpy.types.Mesh) else bpy.data.armatures).remove(dd)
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
