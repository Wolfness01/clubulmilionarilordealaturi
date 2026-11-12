# Rebuilds SM_Toy_Uncommon_BuildingBrick: a classic 2x4 building brick (toy #1, Uncommon).
# Plain round studs, NO logo (generic design, not LEGO). One mesh, one plain material, no texture,
# so Studio can recolour it per mutation (Default red / Gold / Emerald / Diamond).
# Sized for the plot pods (3.8 x 3.7 top pad): 3.6 x 1.8 footprint, ~1.26 studs tall.
# Run in Blender (Text Editor or MCP). Creates collection "Toy_BuildingBrick".
import bpy, bmesh, math, os
from mathutils import Vector, Matrix

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Toy_BuildingBrick"
NAME = "SM_Toy_Uncommon_BuildingBrick"
PITCH = 0.9                      # stud grid spacing (studs); whole brick scales with it
COLS, ROWS = 4, 2                # 2x4 brick
BODY_H = PITCH * 1.2             # classic brick height ratio
STUD_R = PITCH * 0.3             # stud radius
STUD_H = PITCH * 0.2             # stud height
STUD_SEGS = 12                   # round enough on a pod, cheap in tris
BODY_BEVEL = 0.05
STUD_BEVEL = 0.025
COLOR = (170, 24, 26)            # classic brick red, a bit darker for Roblox lighting

bm = bmesh.new()

# body: box with origin at the bottom centre
W, D = COLS * PITCH, ROWS * PITCH
body = bmesh.new()
bmesh.ops.create_cube(body, size=1.0)
bmesh.ops.scale(body, vec=Vector((W, D, BODY_H)), verts=body.verts)
bmesh.ops.translate(body, vec=Vector((0, 0, BODY_H / 2)), verts=body.verts)
bmesh.ops.bevel(body, geom=list(body.verts) + list(body.edges), offset=BODY_BEVEL, segments=1, affect='EDGES', profile=0.5)

def merge(src):
    vm = {v: bm.verts.new(v.co) for v in src.verts}
    for f in src.faces:
        bm.faces.new([vm[v] for v in f.verts])
    src.free()

merge(body)

# studs: closed cylinders sitting on the top face, top rim lightly bevelled
for c in range(COLS):
    for r in range(ROWS):
        x = (c - (COLS - 1) / 2) * PITCH
        y = (r - (ROWS - 1) / 2) * PITCH
        st = bmesh.new()
        bmesh.ops.create_cone(st, cap_ends=True, cap_tris=False, segments=STUD_SEGS,
                              radius1=STUD_R, radius2=STUD_R, depth=STUD_H)
        top_z = max(v.co.z for v in st.verts)
        top_edges = [e for e in st.edges if all(abs(v.co.z - top_z) < 1e-6 for v in e.verts)]
        bmesh.ops.bevel(st, geom=top_edges, offset=STUD_BEVEL, segments=1, affect='EDGES', profile=0.5)
        bmesh.ops.translate(st, vec=Vector((x, y, BODY_H + STUD_H / 2 - 0.002)), verts=st.verts)
        merge(st)

bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])   # cap ngons -> tris

# ---------- object, material ----------
col = bpy.data.collections.get('Toy_BuildingBrick')
if col:
    for o in list(col.objects):
        d = o.data; bpy.data.objects.remove(o, do_unlink=True)
        if d and d.users == 0: bpy.data.meshes.remove(d)
else:
    col = bpy.data.collections.new('Toy_BuildingBrick'); bpy.context.scene.collection.children.link(col)
me = bpy.data.meshes.get(NAME)
if me: bpy.data.meshes.remove(me)
me = bpy.data.meshes.new(NAME)
bm.to_mesh(me); bm.free()
for p in me.polygons: p.use_smooth = False

mat = bpy.data.materials.get('M_Toy_BuildingBrick') or bpy.data.materials.new('M_Toy_BuildingBrick')
mat.use_nodes = True
bsdf = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
srgb = [c / 255 for c in COLOR]
lin = [((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92 for c in srgb]
bsdf.inputs[0].default_value = (lin[0], lin[1], lin[2], 1.0)
bsdf.inputs['Roughness'].default_value = 0.35          # glossy plastic
mat.diffuse_color = (lin[0], lin[1], lin[2], 1.0)
me.materials.append(mat)

ob = bpy.data.objects.new(NAME, me)
col.objects.link(ob)
tris = sum(len(p.vertices) - 2 for p in me.polygons)
print(NAME, 'built:', tris, 'tris, size', tuple(round(v, 3) for v in ob.dimensions))
