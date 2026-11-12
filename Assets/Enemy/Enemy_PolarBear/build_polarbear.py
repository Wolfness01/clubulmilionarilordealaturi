# Rebuilds SK_Enemy_PolarBear (rigid R15 rig, one mesh per bone, 48x8 palette).
# Run in Blender's Text Editor or via MCP. Creates collection "Enemy_PolarBear".
import bpy, bmesh, math, os
from mathutils import Vector, Euler, Matrix

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Enemy_PolarBear"

# ---------- palette / material ----------
# fur, fur shade, black, red, ivory, ice
PAL = [(214,208,190),(160,168,178),(28,26,32),(170,18,24),(238,232,212),(80,160,225)]
W, H = 48, 8
png = os.path.join(DIR, 'T_PolarBear.png')
img = bpy.data.images.get('T_PolarBear')
if img is None:
    if os.path.exists(png):
        img = bpy.data.images.load(png); img.name = 'T_PolarBear'
    else:
        img = bpy.data.images.new('T_PolarBear', W, H)
        px = []
        for y in range(H):
            for x in range(W):
                c = PAL[x // 8]; px += [c[0]/255, c[1]/255, c[2]/255, 1.0]
        img.pixels = px
        img.filepath_raw = png; img.file_format = 'PNG'; img.save()
mat = bpy.data.materials.get('M_PolarBear') or bpy.data.materials.new('M_PolarBear')
mat.use_nodes = True
nt = mat.node_tree
for n in list(nt.nodes):
    if n.type == 'TEX_IMAGE': nt.nodes.remove(n)
bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img; tex.interpolation = 'Closest'
nt.links.new(tex.outputs[0], bsdf.inputs[0])
bsdf.inputs['Roughness'].default_value = 0.8

# ---------- boxes: (bone, center, size, color, rot_deg, bevel) ----------
FUR, SHD, BLK, RED, IVO, ICE = range(6)
S = []
def B(bone, c, s, col, rot=(0,0,0), bev=None): S.append((bone, c, s, col, rot, bev))

B('LowerTorso',(0,0.05,3.35),(3.0,2.5,1.5),FUR)
B('LowerTorso',(0,1.35,3.5),(0.6,0.5,0.55),FUR)                       # stub tail
B('UpperTorso',(0,0.1,4.95),(3.6,2.7,2.3),FUR)
B('UpperTorso',(0,0.45,6.05),(3.1,2.2,0.9),FUR)                       # shoulder hump
B('UpperTorso',(0,-0.2,5.95),(2.5,2.3,0.5),RED)                       # scarf ring
B('UpperTorso',(0.75,-1.4,5.2),(0.6,0.22,1.3),RED,(0,-12,0))          # scarf tail
B('UpperTorso',(0.85,-1.42,4.45),(0.5,0.2,0.35),RED,(0,-20,0),0)      # torn end
for i, x in enumerate((-1.05,-0.75,-0.45)):                           # chest claw scars
    B('UpperTorso',(x,-1.24,4.9-0.05*i),(0.12,0.08,1.0),SHD,(0,-28,0),0)
for i in range(3):                                                    # back scars
    B('UpperTorso',(-0.6+0.6*i,1.47,5.0-0.05*i),(0.12,0.08,0.9),SHD,(0,25,0),0)
B('Head',(0,-0.95,6.9),(2.15,1.9,1.7),FUR)
B('Head',(0,-2.15,6.6),(1.15,1.0,0.6),FUR)                            # upper snout
B('Head',(0,-2.7,6.8),(0.55,0.25,0.32),BLK,bev=0.04)                  # nose
B('Head',(0,-2.0,6.12),(0.95,0.85,0.36),BLK,bev=0)                    # mouth inside
for sx in (1,-1):
    B('Head',(0.8*sx,-0.55,7.85),(0.55,0.35,0.5),FUR,bev=0.06)        # ear
    B('Head',(0.8*sx,-0.74,7.83),(0.32,0.05,0.3),BLK,bev=0)           # inner ear
    B('Head',(0.48*sx,-1.92,7.33),(0.7,0.15,0.18),BLK,(0,-22*sx,0),0) # angry brow
    B('Head',(0.4*sx,-2.47,6.12),(0.16,0.16,0.38),IVO,bev=0)          # upper fang
    B('Head',(0.15*sx,-2.6,6.22),(0.11,0.1,0.18),IVO,bev=0)
    B('EyeGlow',(0.48*sx,-1.88,7.08),(0.42,0.1,0.24),RED,bev=0)       # eyes (Neon in Studio)
B('Jaw',(0,-2.0,5.74),(1.0,1.0,0.36),FUR)
B('Jaw',(0,-1.95,5.95),(0.55,0.6,0.08),RED,bev=0)                     # tongue
for sx in (1,-1):
    B('Jaw',(0.32*sx,-2.38,6.0),(0.14,0.14,0.3),IVO,bev=0)
B('Jaw',(0,-2.48,5.95),(0.4,0.1,0.14),IVO,bev=0)
for side, sx in (('Left',1),('Right',-1)):                            # left = +X
    B(side+'UpperArm',(2.15*sx,0,4.85),(1.25,1.3,1.8),FUR)
    B(side+'LowerArm',(2.2*sx,-0.05,3.35),(1.15,1.2,1.6),FUR)
    B(side+'Hand',(2.2*sx,-0.1,2.2),(1.35,1.4,0.85),FUR)
    B(side+'Hand',(2.2*sx,0.05,1.75),(1.0,0.9,0.06),BLK,bev=0)        # paw pad
    for dx in (-0.4,0,0.4):
        B(side+'Hand',(2.2*sx+dx,-0.86,1.92),(0.18,0.35,0.22),BLK,(-25,0,0),0)
    B(side+'UpperLeg',(0.9*sx,0,2.2),(1.35,1.4,1.25),FUR)
    B(side+'LowerLeg',(0.9*sx,0,1.15),(1.2,1.25,1.0),FUR)
    B(side+'Foot',(0.9*sx,-0.25,0.32),(1.35,1.85,0.64),FUR)
    for dx in (-0.4,0,0.4):
        B(side+'Foot',(0.9*sx+dx,-1.27,0.14),(0.18,0.3,0.2),BLK,(-15,0,0),0)
# ice crust on left shoulder
B('LeftUpperArm',(2.15,0.0,5.75),(1.45,1.5,0.35),ICE,bev=0.06)
B('LeftUpperArm',(2.3,-0.3,6.15),(0.3,0.3,0.7),ICE,(0,-20,10),0.04)
B('LeftUpperArm',(2.0,0.3,6.25),(0.32,0.32,0.9),ICE,(15,10,0),0.04)
B('LeftUpperArm',(2.6,0.35,6.0),(0.25,0.25,0.5),ICE,(0,-35,0),0.04)
B('UpperTorso',(1.25,0.6,6.6),(0.3,0.3,0.7),ICE,(10,-15,0),0.04)

# ---------- bones ----------
BONES = [
 ('Root',None,(0,0,0),(0,0,0.6)),
 ('HumanoidRootNode','Root',(0,0,2.8),(0,0,3.4)),
 ('LowerTorso','HumanoidRootNode',(0,0,2.8),(0,0,3.8)),
 ('UpperTorso','LowerTorso',(0,0,3.8),(0,0,6.1)),
 ('Head','UpperTorso',(0,-0.4,6.0),(0,-1.2,7.6)),
 ('Jaw','Head',(0,-1.45,6.2),(0,-2.5,6.0)),          # +X rotation opens the jaw
 ('EyeGlow','Head',(0,-1.85,7.05),(0,-2.25,7.05)),
]
for side, sx in (('Left',1),('Right',-1)):
    BONES += [
     (side+'UpperArm','UpperTorso',(2.1*sx,0,5.7),(2.15*sx,0,4.1)),
     (side+'LowerArm',side+'UpperArm',(2.15*sx,0,4.1),(2.2*sx,0,2.6)),
     (side+'Hand',side+'LowerArm',(2.2*sx,0,2.6),(2.2*sx,0,1.8)),
     (side+'UpperLeg','LowerTorso',(0.9*sx,0,2.8),(0.9*sx,0,1.65)),
     (side+'LowerLeg',side+'UpperLeg',(0.9*sx,0,1.65),(0.9*sx,0,0.65)),
     (side+'Foot',side+'LowerLeg',(0.9*sx,0,0.65),(0.9*sx,0,0.05)),
    ]

# ---------- build ----------
PREFIX = 'PB_'   # stripped on export so meshes are named exactly like bones
col = bpy.data.collections.get('Enemy_PolarBear')
if col:
    for o in list(col.objects): bpy.data.objects.remove(o, do_unlink=True)
else:
    col = bpy.data.collections.new('Enemy_PolarBear'); bpy.context.scene.collection.children.link(col)
ad = bpy.data.armatures.get('SK_Enemy_PolarBear')
if ad: bpy.data.armatures.remove(ad)
ad = bpy.data.armatures.new('SK_Enemy_PolarBear')
arm = bpy.data.objects.new(PREFIX+'SK_Enemy_PolarBear', ad); col.objects.link(arm)
if bpy.context.object and bpy.context.object.mode != 'OBJECT':
    bpy.ops.object.mode_set(mode='OBJECT')
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode='EDIT')
for n, p, h, t in BONES:
    e = ad.edit_bones.new(n); e.head = h; e.tail = t
    if p: e.parent = ad.edit_bones[p]; e.use_connect = False
bpy.ops.object.mode_set(mode='OBJECT')

parts = {}
for bone, c, s, colr, rot, bev in S:
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(s), verts=bm.verts)
    b = bev if bev is not None else min(0.12, min(s)*0.12)
    if b and b > 0:
        bmesh.ops.bevel(bm, geom=list(bm.verts)+list(bm.edges), offset=b, segments=1, affect='EDGES', profile=0.5)
    m = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=Matrix.Translation(Vector(c)) @ m, verts=bm.verts)
    parts.setdefault(bone, []).append((bm, colr))
for bone, lst in parts.items():
    me = bpy.data.meshes.new(PREFIX+bone)
    out = bmesh.new(); uvl = out.loops.layers.uv.new('UVMap')
    for bm, colr in lst:
        vm = {v: out.verts.new(v.co) for v in bm.verts}
        for f in bm.faces:
            nf = out.faces.new([vm[v] for v in f.verts])
            for l in nf.loops: l[uvl].uv = ((colr+0.5)/6.0, 0.5)
        bm.free()
    bmesh.ops.recalc_face_normals(out, faces=out.faces)
    out.to_mesh(me); out.free()
    me.materials.append(mat)
    ob = bpy.data.objects.new(PREFIX+bone, me); col.objects.link(ob); ob.parent = arm
    vg = ob.vertex_groups.new(name=bone); vg.add(list(range(len(me.vertices))), 1.0, 'REPLACE')
    md = ob.modifiers.new('Armature', 'ARMATURE'); md.object = arm
print('PolarBear built:', sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in col.objects if o.type == 'MESH'), 'tris')
