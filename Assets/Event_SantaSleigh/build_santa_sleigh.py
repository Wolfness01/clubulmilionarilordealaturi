# Builds the event Santa: jolly Santa in a flying sleigh pulled by 4 reindeer (no red nose: IP rule).
# Headless:  blender --background --factory-startup --python build_santa_sleigh.py
# Output (this folder): SM_Event_SantaSleigh.fbx/.blend, T_SantaSleigh.png, Render_SantaSleigh*.png
#
# Every moving piece is its own mesh so Studio can animate it procedurally (no skeleton):
#   Sleigh, Sleigh_Glow (lanterns -> Neon), Santa_Body, Santa_ArmL, Santa_ArmR,
#   Reindeer<1-4>_Body, Reindeer<n>_LegFL/LegFR/LegBL/LegBR
# Hinges (shoulders / hips) are printed in Blender coords; Studio = (-x, z, y).
# Facing -Y, 1 unit = 1 stud, origin = ground under the sleigh centre.
import bpy, bmesh, math, os, json
from mathutils import Vector, Euler, Matrix

DIR = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else \
    r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Event_SantaSleigh"
NAME = "SantaSleigh"

PAL = [
    (165, 18, 28),   # 0 RED   suit / sleigh
    (100, 10, 18),   # 1 DRED  sleigh floor, shading
    (238, 236, 230), # 2 WHT   fur, beard
    (26, 24, 28),    # 3 BLK   boots, belt, eyes, nose
    (225, 170, 35),  # 4 GLD   trim, runners, bells
    (225, 160, 125), # 5 SKN   face
    (235, 110, 110), # 6 PINK  cheeks, nose
    (30, 115, 55),   # 7 GRN   seat, blanket
    (120, 70, 36),   # 8 BRN   reindeer
    (196, 150, 98),  # 9 LBR   muzzle, belly
    (60, 36, 20),    # 10 DBR  hooves
    (222, 200, 150), # 11 TAN  antlers
    (130, 85, 45),   # 12 SACK burlap
    (40, 120, 230),  # 13 BLUE present
    (150, 60, 220),  # 14 PURP present
    (255, 225, 140), # 15 GLOW lantern (Neon in Studio)
]
(RED, DRED, WHT, BLK, GLD, SKN, PINK, GRN, BRN, LBR, DBR, TAN, SACK, BLUE, PURP, GLOW) = range(len(PAL))
N = len(PAL)
SW = 8

OBJS = {}     # name -> list of (bmesh, colour)
HINGES = {}   # name -> hinge point (Blender coords)


def _bevel(bm, s, bev):
    b = bev if bev is not None else min(0.08, min(s) * 0.12)
    if b and b > 0.005:
        bmesh.ops.bevel(bm, geom=list(bm.verts) + list(bm.edges), offset=b, segments=1, affect='EDGES', profile=0.5)


def B(obj, c, s, col, rot=(0, 0, 0), bev=None, off=(0, 0, 0)):
    """Box centred at c, size s, rotated rot (deg, XYZ)."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(s), verts=bm.verts)
    _bevel(bm, s, bev)
    m = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=Matrix.Translation(Vector(c) + Vector(off)) @ m, verts=bm.verts)
    OBJS.setdefault(obj, []).append((bm, col))


def SEG(obj, a, b, w, col, d=None, bev=None, off=(0, 0, 0)):
    """Box from point a to point b, cross-section w x d."""
    a, b = Vector(a), Vector(b)
    v = b - a
    d = d or w
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector((w, d, v.length + w * 0.3)), verts=bm.verts)
    _bevel(bm, (w, d, v.length), bev)
    q = Vector((0, 0, 1)).rotation_difference(v.normalized())
    bmesh.ops.transform(bm, matrix=Matrix.Translation((a + b) / 2 + Vector(off)) @ q.to_matrix().to_4x4(), verts=bm.verts)
    OBJS.setdefault(obj, []).append((bm, col))


# ======================= SLEIGH =======================
S = "Sleigh"
B(S, (0, 0.5, 1.0), (4.4, 9.4, 0.3), DRED)                      # floor
for sx in (1, -1):
    B(S, (2.15 * sx, 0.5, 1.9), (0.3, 9.2, 1.6), RED)            # side walls
    B(S, (2.15 * sx, 0.5, 2.75), (0.5, 9.3, 0.16), GLD, bev=0.04)  # top trim
    B(S, (2.32 * sx, 0.5, 1.45), (0.06, 8.8, 0.14), GLD, bev=0)  # side stripe
    for y in (-2.2, 0.5, 3.2):                                    # gold swirl dots on the sides
        B(S, (2.33 * sx, y, 2.05), (0.06, 0.55, 0.55), GLD, (45, 0, 0), bev=0)
    B(S, (2.15 * sx, 4.0, 3.05), (0.3, 2.0, 0.8), RED)           # rear wall rises
    B(S, (2.15 * sx, 4.0, 3.5), (0.5, 2.1, 0.16), GLD, bev=0.04)
    # runners: struts, bar, curl at the front, small upturn at the back
    for y in (-2.4, 1.0, 4.0):
        B(S, (1.9 * sx, y, 0.6), (0.2, 0.2, 0.9), GLD, bev=0.02)
    SEG(S, (1.9 * sx, -3.5, 0.12), (1.9 * sx, 4.6, 0.12), 0.26, GLD, d=0.22, bev=0.03)
    SEG(S, (1.9 * sx, 4.6, 0.12), (1.9 * sx, 5.3, 0.5), 0.26, GLD, d=0.22, bev=0.03)
    pts = []
    for i in range(12):
        t = math.radians(i * 23)
        r = 1.0 - 0.32 * i / 11
        pts.append((1.9 * sx, -3.5 - r * math.sin(t), 0.12 + 1.0 - r * math.cos(t) - (1.0 - r) * 0.0))
    for p, q in zip(pts, pts[1:]):
        SEG(S, p, q, 0.24, GLD, d=0.2, bev=0.02)
    # lantern frames (glass is in Sleigh_Glow)
    B(S, (2.2 * sx, -3.7, 2.75), (0.12, 0.12, 0.7), GLD, bev=0)
    B(S, (2.2 * sx, -3.7, 3.12), (0.5, 0.5, 0.12), GLD, bev=0.02)
    B(S, (2.2 * sx, -3.7, 3.72), (0.5, 0.5, 0.12), GLD, bev=0.02)
    B(S, (2.2 * sx, -3.7, 3.88), (0.22, 0.22, 0.22), GLD, bev=0.02)
    B("Sleigh_Glow", (2.2 * sx, -3.7, 3.42), (0.38, 0.38, 0.48), GLOW, bev=0.02)
B(S, (0, -3.75, 1.8), (4.4, 0.3, 1.4), RED)                     # front wall
B(S, (0, -4.05, 2.75), (4.0, 0.35, 1.2), RED, (-25, 0, 0))      # curved dash
B(S, (0, -4.3, 3.35), (4.2, 0.3, 0.18), GLD, (-25, 0, 0), bev=0.04)
B(S, (0, -4.12, 2.6), (0.7, 0.1, 0.7), GLD, (-25, 0, 45), bev=0.03)  # dash emblem
B(S, (0, 5.05, 2.2), (4.4, 0.3, 2.2), RED)                      # back wall
B(S, (0, 5.05, 3.35), (4.6, 0.5, 0.16), GLD, bev=0.04)
B(S, (0, 1.3, 1.6), (3.8, 2.6, 0.9), GRN)                       # seat
B(S, (0, 2.75, 2.75), (4.0, 0.35, 2.8), RED)                    # seat back
B(S, (0, 2.6, 2.95), (3.7, 0.12, 2.2), GRN)                     # seat back cushion
B(S, (0, 2.75, 4.2), (4.2, 0.5, 0.16), GLD, bev=0.04)
B(S, (0, -1.6, 1.25), (3.6, 3.0, 0.08), GRN, bev=0)             # floor mat
# sack of presents in the back
B(S, (0, 3.9, 2.6), (3.2, 1.9, 2.4), SACK)
B(S, (0, 3.9, 3.95), (2.4, 1.6, 0.6), SACK)
B(S, (-0.75, 3.75, 4.55), (1.0, 1.0, 1.0), BLUE, (8, 12, -10))
B(S, (-0.75, 3.75, 4.55), (1.06, 0.22, 1.06), GLD, (8, 12, -10), bev=0)
B(S, (-0.75, 3.75, 4.55), (0.22, 1.06, 1.06), GLD, (8, 12, -10), bev=0)
B(S, (0.8, 4.1, 4.45), (0.9, 0.9, 0.9), PURP, (-8, -10, 15))
B(S, (0.8, 4.1, 4.45), (0.96, 0.96, 0.2), WHT, (-8, -10, 15), bev=0)
B(S, (0.1, 4.35, 4.95), (0.8, 0.8, 0.8), GRN, (5, 0, 30))
B(S, (0.1, 4.35, 4.95), (0.86, 0.18, 0.86), RED, (5, 0, 30), bev=0)

# ======================= SANTA (seated, jolly) =======================
P = "Santa_Body"
B(P, (0, 1.2, 2.55), (2.4, 1.8, 0.9), RED)                      # hips
for sx in (1, -1):
    B(P, (0.6 * sx, 0.1, 2.5), (0.95, 2.1, 0.9), RED)           # thighs forward
    B(P, (0.6 * sx, -0.85, 1.9), (0.85, 0.85, 1.2), BLK)         # boot shaft
    B(P, (0.6 * sx, -0.85, 2.35), (0.95, 0.95, 0.28), WHT, bev=0.05)  # boot fur
    B(P, (0.6 * sx, -1.15, 1.42), (0.95, 1.4, 0.5), BLK)         # boot toe
B(P, (0, 1.05, 3.45), (2.8, 2.3, 1.5), RED)                     # belly
B(P, (0, 1.05, 3.0), (2.9, 2.4, 0.42), BLK, bev=0.04)           # belt
B(P, (0, -0.17, 3.0), (0.75, 0.12, 0.55), GLD, bev=0.03)        # buckle
B(P, (0, -0.22, 3.0), (0.35, 0.05, 0.25), BLK, bev=0)
B(P, (0, 1.15, 4.4), (2.4, 1.9, 0.9), RED)                      # chest
B(P, (0, -0.13, 3.75), (0.45, 0.1, 1.6), WHT, bev=0.03)         # coat fur strip
B(P, (0, 1.0, 5.4), (1.6, 1.5, 1.3), SKN)                       # head
B(P, (0, 0.18, 5.35), (0.42, 0.3, 0.36), PINK, bev=0.06)        # nose
for sx in (1, -1):
    B(P, (0.52 * sx, 0.24, 5.22), (0.32, 0.05, 0.22), PINK, bev=0)    # rosy cheeks
    B(P, (0.34 * sx, 0.23, 5.66), (0.17, 0.05, 0.22), BLK, bev=0)     # eyes
    B(P, (0.38 * sx, 0.2, 5.9), (0.46, 0.14, 0.13), WHT, (0, 10 * sx, 0), 0.03)  # brows (happy)
    B(P, (0.36 * sx, 0.1, 5.12), (0.72, 0.3, 0.26), WHT, (0, -14 * sx, 0), 0.06)  # mustache
    B(P, (0.85 * sx, 0.55, 5.0), (0.35, 1.0, 1.0), WHT, bev=0.06)     # side beard
B(P, (0, 0.35, 4.7), (1.8, 0.6, 1.0), WHT)                       # beard
B(P, (0, 0.25, 4.15), (1.3, 0.5, 0.7), WHT)
B(P, (0, 0.22, 3.8), (0.7, 0.4, 0.4), WHT, bev=0.06)
B(P, (0, 0.04, 4.95), (0.6, 0.06, 0.12), DRED, bev=0)            # smile
B(P, (0, 1.0, 6.15), (1.85, 1.75, 0.42), WHT, bev=0.08)          # hat brim
B(P, (0, 1.1, 6.6), (1.45, 1.45, 0.6), RED)
B(P, (0, 1.4, 7.0), (1.05, 1.05, 0.55), RED, (25, 0, 0))
B(P, (0, 1.85, 7.2), (0.65, 0.75, 0.42), RED, (50, 0, 0))
B(P, (0, 2.25, 7.1), (0.52, 0.52, 0.52), WHT, bev=0.1)           # pompom

for side, sx in (("L", 1), ("R", -1)):
    A = "Santa_Arm" + side
    sh = (1.4 * sx, 1.15, 4.55)
    el = (1.55 * sx, 0.45, 3.65)
    ha = (1.05 * sx, -0.45, 3.45)
    HINGES[A] = sh
    B(A, sh, (0.85, 0.85, 0.85), RED)                              # shoulder ball
    SEG(A, sh, el, 0.78, RED)
    SEG(A, el, ha, 0.7, RED)
    SEG(A, (1.15 * sx, -0.18, 3.5), (1.1 * sx, -0.33, 3.47), 0.85, WHT, bev=0.05)  # cuff
    B(A, (1.03 * sx, -0.62, 3.42), (0.62, 0.6, 0.6), BLK)          # glove (holds the reins)
    HINGES[A + "_Hand"] = (1.03 * sx, -0.75, 3.42)

# ======================= REINDEER =======================
ROWS = [(-9.0, 1.45), (-15.2, 1.45)]       # (y, |x|) of the two pairs
LAYOUT = []
n = 0
for y, ax in ROWS:
    for sx in (1, -1):
        n += 1
        LAYOUT.append((n, (ax * sx, y, 0.0)))


def reindeer(i, o):
    Bd = "Reindeer%d_Body" % i
    B(Bd, (0, 0, 3.2), (1.5, 3.4, 1.5), BRN, off=o)
    B(Bd, (0, 0.1, 2.48), (1.2, 2.6, 0.12), LBR, bev=0, off=o)        # belly
    B(Bd, (0, -1.55, 3.45), (1.4, 0.7, 1.4), LBR, off=o)              # chest fluff
    SEG(Bd, (0, -1.4, 3.6), (0, -2.15, 4.85), 0.85, BRN, off=o)       # neck
    B(Bd, (0, -2.45, 5.2), (0.95, 1.15, 0.9), BRN, off=o)             # head
    B(Bd, (0, -3.15, 5.0), (0.72, 0.8, 0.58), LBR, off=o)             # muzzle
    B(Bd, (0, -3.56, 5.12), (0.34, 0.12, 0.26), BLK, bev=0.03, off=o)  # nose (dark)
    for sx in (1, -1):
        B(Bd, (0.48 * sx, -2.75, 5.42), (0.05, 0.22, 0.22), BLK, bev=0, off=o)   # eyes
        B(Bd, (0.48 * sx, -2.7, 5.48), (0.06, 0.08, 0.08), WHT, bev=0, off=o)    # eye shine
        B(Bd, (0.62 * sx, -2.15, 5.55), (0.5, 0.18, 0.26), BRN, (0, 25 * sx, 0), off=o)  # ears
        # antlers
        SEG(Bd, (0.25 * sx, -2.3, 5.6), (0.55 * sx, -2.1, 6.5), 0.17, TAN, bev=0.02, off=o)
        SEG(Bd, (0.55 * sx, -2.1, 6.5), (0.95 * sx, -1.8, 7.25), 0.15, TAN, bev=0.02, off=o)
        SEG(Bd, (0.48 * sx, -2.15, 6.25), (0.32 * sx, -2.65, 6.8), 0.13, TAN, bev=0.02, off=o)
        SEG(Bd, (0.75 * sx, -1.95, 6.85), (1.2 * sx, -2.3, 7.35), 0.13, TAN, bev=0.02, off=o)
        SEG(Bd, (0.85 * sx, -1.88, 7.0), (0.72 * sx, -1.4, 7.55), 0.12, TAN, bev=0.02, off=o)
        B(Bd, (0.42 * sx, -1.35, 2.75), (0.24, 0.24, 0.24), GLD, (0, 0, 45), 0.03, off=o)  # bells
    B(Bd, (0, -1.42, 2.6), (0.28, 0.28, 0.28), GLD, (0, 0, 45), 0.03, off=o)
    B(Bd, (0, -1.15, 3.2), (1.62, 0.22, 1.62), RED, bev=0.03, off=o)     # chest strap
    B(Bd, (0, -1.85, 4.25), (1.0, 0.22, 1.0), RED, (-58, 0, 0), 0.03, off=o)  # collar
    B(Bd, (0, -0.35, 3.2), (1.62, 0.32, 1.62), RED, bev=0.03, off=o)     # girth strap
    B(Bd, (0, 0.25, 4.0), (1.62, 1.3, 0.1), GRN, bev=0, off=o)           # saddle blanket
    for sx in (1, -1):
        B(Bd, (0.8 * sx, 0.25, 3.7), (0.06, 1.3, 0.55), GRN, bev=0, off=o)
        B(Bd, (0.83 * sx, 0.25, 3.45), (0.05, 1.32, 0.08), GLD, bev=0, off=o)
    B(Bd, (0, 1.75, 3.65), (0.4, 0.32, 0.55), WHT, (-30, 0, 0), off=o)   # tail
    # legs, each hinged at the top
    for key, (lx, ly, thick) in {"FL": (0.45, -1.15, 0.42), "FR": (-0.45, -1.15, 0.42),
                                 "BL": (0.45, 1.15, 0.52), "BR": (-0.45, 1.15, 0.52)}.items():
        L = "Reindeer%d_Leg%s" % (i, key)
        top = (lx, ly, 2.95)
        HINGES[L] = tuple(Vector(top) + Vector(o))
        SEG(L, top, (lx, ly, 1.45), thick, BRN, off=o)
        SEG(L, (lx, ly, 1.45), (lx, ly, 0.3), 0.32, BRN, off=o)
        B(L, (lx, ly - 0.05, 0.15), (0.42, 0.5, 0.3), DBR, bev=0.03, off=o)
    HINGES[Bd + "_Collar"] = tuple(Vector((0, -1.95, 4.3)) + Vector(o))


for i, o in LAYOUT:
    reindeer(i, o)


# ======================= build in Blender =======================
def build():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    os.makedirs(DIR, exist_ok=True)
    # palette
    png = os.path.join(DIR, "T_" + NAME + ".png")
    img = bpy.data.images.new("T_" + NAME, N * SW, 8)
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
    mat = bpy.data.materials.new("M_" + NAME)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(nd for nd in nt.nodes if nd.type == 'BSDF_PRINCIPLED')
    tex = nt.nodes.new('ShaderNodeTexImage')
    tex.image = img
    tex.interpolation = 'Closest'
    nt.links.new(tex.outputs[0], bsdf.inputs[0])
    bsdf.inputs['Roughness'].default_value = 0.75

    col = bpy.data.collections.new("Event_" + NAME)
    bpy.context.scene.collection.children.link(col)
    made, total = [], 0
    for name, lst in OBJS.items():
        me = bpy.data.meshes.new(name)
        out = bmesh.new()
        uvl = out.loops.layers.uv.new('UVMap')
        for bm, c in lst:
            vm = {v: out.verts.new(v.co) for v in bm.verts}
            for f in bm.faces:
                nf = out.faces.new([vm[v] for v in f.verts])
                for l in nf.loops:
                    l[uvl].uv = ((c + 0.5) / N, 0.5)
            bm.free()
        bmesh.ops.recalc_face_normals(out, faces=out.faces)
        out.to_mesh(me)
        out.free()
        me.materials.append(mat)
        ob = bpy.data.objects.new(name, me)
        col.objects.link(ob)
        # origin at the hinge if the piece has one (handy in Blender; Studio uses the printed table)
        if name in HINGES:
            h = Vector(HINGES[name])
            me.transform(Matrix.Translation(-h))
            ob.location = h
        tris = sum(len(p.vertices) - 2 for p in me.polygons)
        total += tris
        made.append(ob)
        print("MESH", name, "tris", tris)
    print("TOTAL tris", total)
    # Studio = (-x, z, y). Imported MeshParts sit at their bounding-box centre, so hinges are given
    # relative to the centre of the part they belong to ("Santa_ArmL_Hand" -> part Santa_ArmL).
    centres = {}
    for ob in made:
        ws = [ob.location + v.co for v in ob.data.vertices]  # matrix_world isn't refreshed yet
        centres[ob.name] = Vector([(min(w[k] for w in ws) + max(w[k] for w in ws)) / 2 for k in range(3)])
    rel = {}
    for k, v in HINGES.items():
        part = k if k in centres else k.rsplit("_", 1)[0]
        d = Vector(v) - centres[part]
        rel[k] = {"part": part, "offset": [round(-d.x, 3), round(d.z, 3), round(d.y, 3)]}
    print("HINGES_REL", json.dumps(rel))
    with open(os.path.join(DIR, "hinges_studio.json"), "w") as f:
        json.dump(rel, f, indent=1)

    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(DIR, "SM_Event_" + NAME + ".blend"))
    bpy.ops.object.select_all(action='DESELECT')
    for ob in made:
        ob.select_set(True)
    bpy.context.view_layer.objects.active = made[0]
    bpy.ops.export_scene.fbx(filepath=os.path.join(DIR, "SM_Event_" + NAME + ".fbx"), use_selection=True,
                             axis_forward='-Z', axis_up='Y', apply_scale_options='FBX_SCALE_ALL',
                             object_types={'MESH'}, add_leaf_bones=False, path_mode='COPY', embed_textures=True)
    return made


def render(made):
    sc = bpy.context.scene
    for eng in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE', 'BLENDER_WORKBENCH'):
        try:
            sc.render.engine = eng
            break
        except TypeError:
            pass
    sc.render.resolution_x = sc.render.resolution_y = 768
    sc.render.film_transparent = True
    sc.view_settings.view_transform = 'Standard'
    world = bpy.data.worlds.new("W")
    world.use_nodes = True
    bg = next(nd for nd in world.node_tree.nodes if nd.type == 'BACKGROUND')
    bg.inputs[0].default_value = (0.7, 0.75, 0.85, 1)
    bg.inputs[1].default_value = 0.8
    sc.world = world
    sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", 'SUN'))
    sun.data.energy = 3.5
    sun.rotation_euler = (math.radians(50), math.radians(10), math.radians(-35))
    sc.collection.objects.link(sun)
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    centre = Vector((0, -6.8, 3.0))
    for tag, d, lens in (("", Vector((-1.0, -0.8, 0.55)), 35), ("_Side", Vector((-1, 0.05, 0.12)), 35),
                         ("_Santa", Vector((-0.5, -1.0, 0.35)), 50)):
        c = centre if tag != "_Santa" else Vector((0, 0.5, 4.0))
        dist = 30 if tag != "_Santa" else 13
        cam.data.lens = lens
        cam.location = c + d.normalized() * dist
        cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = os.path.join(DIR, "Render_" + NAME + tag + ".png")
        bpy.ops.render.render(write_still=True)


made = build()
render(made)
print("DONE")
