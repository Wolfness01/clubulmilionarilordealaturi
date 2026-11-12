# Rebuilds SK_Enemy_FrostBird (version 1, the one used in Studio): tall shaggy white bird-man
# (meme "opium bird" idea, renamed because Roblox filters drug references).
# Rigid R15 rig + Jaw (lower beak) + EyeGlow, one mesh per bone, palette texture.
# Feathers are thin hanging strips placed in rings (seeded random, so re-runs are identical).
# Run in Blender (Text Editor or MCP). Creates collection "Enemy_FrostBird"; meshes prefixed "FB_".
import bpy, bmesh, math, os, random
from mathutils import Vector, Euler, Matrix

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Enemy_FrostBird"
NAME = "FrostBird"
PREFIX = "FB_"
SCALE = 1.0   # ~9.7 studs tall including the crest

PAL = [
    (238, 238, 236), # 0 WHT feathers
    (198, 204, 214), # 1 SHD shaded feathers / core
    (150, 152, 150), # 2 BEAK grey
    (14, 14, 18),    # 3 BLK eyes
    (255, 30, 30),   # 4 GLOW pupils (Neon in Studio)
    (85, 85, 92),    # 5 TALON dark grey
]
WHT, SHD, BEAK, BLK, GLOW, TAL = range(6)
N = len(PAL)
SW = 8
W, H = N * SW, 8

rng = random.Random(7)
S = []
def B(bone, c, s, col, rot=(0, 0, 0), bev=None): S.append((bone, c, s, col, rot, bev))

def shag(bone, cx, cy, ztop, rx, ry, count, lmin, lmax, tilt=8, width=0.32, thick=0.12,
         skip_front=False, shade_every=4, jitter=0.12):
    """Ring of feather strips hanging down from height ztop around an ellipse."""
    for i in range(count):
        a = 2 * math.pi * (i + rng.uniform(-0.25, 0.25)) / count
        nx, ny = math.cos(a), math.sin(a)
        if skip_front and ny < -0.55:
            continue
        L = rng.uniform(lmin, lmax)
        z0 = ztop + rng.uniform(-jitter, jitter)
        p = (cx + rx * nx, cy + ry * ny, z0 - L / 2)
        yaw = math.degrees(a) - 90
        col = SHD if (i % shade_every == 0) else WHT
        B(bone, p, (width * rng.uniform(0.8, 1.2), thick, L), col,
          (tilt + rng.uniform(-4, 4), 0, yaw), 0)

# ---------- LowerTorso: hips core + long fur over the thighs ----------
B('LowerTorso', (0, 0, 4.1), (2.0, 1.6, 1.2), SHD)
shag('LowerTorso', 0, 0, 4.7, 1.15, 0.95, 20, 2.0, 2.7, tilt=10)

# ---------- UpperTorso: core + three shag layers + spiky shoulder ruff ----------
B('UpperTorso', (0, 0, 5.85), (2.2, 1.7, 2.5), SHD)
shag('UpperTorso', 0, 0, 7.1, 1.2, 1.0, 22, 1.3, 1.9, tilt=10)
shag('UpperTorso', 0, 0, 6.2, 1.24, 1.04, 22, 1.2, 1.8, tilt=9)
shag('UpperTorso', 0, 0, 5.3, 1.22, 1.02, 20, 1.0, 1.6, tilt=8)
shag('UpperTorso', 0, 0, 7.45, 1.15, 0.95, 24, 1.1, 1.5, tilt=62, width=0.26)  # spiky shoulder ruff
B('UpperTorso', (0, -0.1, 7.35), (1.2, 1.1, 0.6), WHT)                          # neck

# ---------- Head: head, spiky crown, ruff, brow fringe, cheek tufts, eyes, upper beak ----------
B('Head', (0, -0.15, 8.1), (1.3, 1.15, 1.15), WHT)
# spiky crown radiating in every direction (dandelion-like)
for i in range(22):
    a = 2 * math.pi * i / 22
    L = rng.uniform(0.7, 1.25)
    out = rng.uniform(25, 70)                      # how far it leans out from vertical
    dx, dy = math.cos(a), math.sin(a)
    if dy < -0.6 and out > 45:                     # keep the face clear
        out = 30
    p = (0.35 * dx + dx * L * 0.5 * math.sin(math.radians(out)),
         -0.15 + 0.35 * dy + dy * L * 0.5 * math.sin(math.radians(out)),
         8.6 + L * 0.5 * math.cos(math.radians(out)))
    # tilt the strip's +Z toward (dx, dy): rotate about X by -out*dy and about Y by out*dx
    B('Head', p, (0.2, 0.12, L), WHT if i % 3 else SHD, (-out * dy, out * dx, 0), 0)
shag('Head', 0, -0.15, 8.55, 0.72, 0.64, 16, 0.7, 1.05, tilt=28, width=0.24, skip_front=True)
shag('Head', 0, -0.15, 8.78, 0.7, 0.63, 16, 0.32, 0.5, tilt=22, width=0.22, jitter=0.04)   # brow fringe
for sx in (1, -1):                                                                          # cheek tufts
    for k in range(3):
        B('Head', (0.6 * sx, -0.62 + 0.12 * k, 7.75 - 0.05 * k), (0.2, 0.1, 0.75 - 0.1 * k), WHT, (12, -14 * sx, 0), 0)
for sx in (1, -1):
    B('Head', (0.3 * sx, -0.74, 8.18), (0.24, 0.05, 0.14), BLK, (0, 18 * sx, 0), 0)   # slanted eye
B('Head', (0, -0.95, 7.35), (0.2, 0.24, 1.55), BEAK, (-18, 0, 0), 0.03)               # long thin beak
B('Head', (0, -1.22, 6.6), (0.17, 0.2, 0.2), BEAK, (-35, 0, 0), 0.02)                 # hooked tip

# ---------- EyeGlow: tiny red pupils ----------
for sx in (1, -1):
    B('EyeGlow', (0.32 * sx, -0.77, 8.18), (0.07, 0.03, 0.07), GLOW, bev=0)

# ---------- Jaw: lower beak ----------
B('Jaw', (0, -0.84, 7.3), (0.15, 0.18, 1.2), BEAK, (-18, 0, 0), 0.02)

# ---------- Arms (long, fringed) and legs (shaggy), left = +X ----------
for side, sx in (('Left', 1), ('Right', -1)):
    ax = 1.4 * sx
    B(side + 'UpperArm', (ax, 0, 5.95), (0.6, 0.6, 1.8), SHD)
    shag(side + 'UpperArm', ax, 0, 7.0, 0.42, 0.42, 9, 1.4, 1.9, tilt=10, width=0.28)
    B(side + 'LowerArm', (ax, 0, 4.15), (0.5, 0.5, 1.8), SHD)
    shag(side + 'LowerArm', ax, 0, 5.1, 0.4, 0.4, 11, 1.9, 2.7, tilt=12, width=0.28)   # long fringe
    B(side + 'Hand', (ax, 0, 2.85), (0.42, 0.42, 0.6), SHD)
    for dx in (-0.14, 0.0, 0.14):
        B(side + 'Hand', (ax + dx, -0.12, 2.3), (0.08, 0.08, 0.6), TAL, (12, 0, 0), 0)  # claws
    lx = 0.55 * sx
    B(side + 'UpperLeg', (lx, 0, 2.8), (0.6, 0.6, 1.6), SHD)
    shag(side + 'UpperLeg', lx, 0, 3.65, 0.38, 0.38, 9, 1.2, 1.7, tilt=6, width=0.26)
    B(side + 'LowerLeg', (lx, 0, 1.35), (0.4, 0.4, 1.4), SHD)
    shag(side + 'LowerLeg', lx, 0, 2.05, 0.3, 0.3, 8, 1.0, 1.45, tilt=6, width=0.24)
    B(side + 'Foot', (lx, 0, 0.35), (0.22, 0.22, 0.55), TAL, bev=0.02)                  # ankle
    for ang in (-28, 0, 28):
        r = math.radians(ang)
        B(side + 'Foot', (lx - 0.32 * math.sin(r), -0.32 * math.cos(r), 0.05), (0.11, 0.62, 0.1), TAL, (0, 0, ang), 0)
    B(side + 'Foot', (lx, 0.25, 0.05), (0.1, 0.4, 0.1), TAL, bev=0)                     # back toe

# ---------- bones ----------
BONES = [
    ('Root', None, (0, 0, 0), (0, 0, 0.6)),
    ('HumanoidRootNode', 'Root', (0, 0, 3.6), (0, 0, 4.2)),
    ('LowerTorso', 'HumanoidRootNode', (0, 0, 3.6), (0, 0, 4.6)),
    ('UpperTorso', 'LowerTorso', (0, 0, 4.6), (0, 0, 7.2)),
    ('Head', 'UpperTorso', (0, -0.1, 7.3), (0, -0.1, 8.6)),
    ('Jaw', 'Head', (0, -0.72, 7.85), (0, -1.1, 6.75)),    # +X rotation opens the beak
    ('EyeGlow', 'Head', (0, -0.76, 8.18), (0, -0.98, 8.18)),
]
for side, sx in (('Left', 1), ('Right', -1)):
    BONES += [
        (side + 'UpperArm', 'UpperTorso', (1.4 * sx, 0, 6.85), (1.4 * sx, 0, 5.05)),
        (side + 'LowerArm', side + 'UpperArm', (1.4 * sx, 0, 5.05), (1.4 * sx, 0, 3.25)),
        (side + 'Hand', side + 'LowerArm', (1.4 * sx, 0, 3.25), (1.4 * sx, 0, 2.5)),
        (side + 'UpperLeg', 'LowerTorso', (0.55 * sx, 0, 3.6), (0.55 * sx, 0, 2.05)),
        (side + 'LowerLeg', side + 'UpperLeg', (0.55 * sx, 0, 2.05), (0.55 * sx, 0, 0.62)),
        (side + 'Foot', side + 'LowerLeg', (0.55 * sx, 0, 0.62), (0.55 * sx, 0, 0.02)),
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
bsdf.inputs['Roughness'].default_value = 0.85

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
