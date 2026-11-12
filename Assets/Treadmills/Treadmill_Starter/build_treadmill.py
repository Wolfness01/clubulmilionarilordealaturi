# Treadmill build script (Steal a Present!). Starter tier.
# Run in Blender: exec(open(r"<this file>").read())
# Makes two objects (Blender -Y = front, the runner faces the console):
#   SM_Treadmill_Starter       frame, one mesh, colours from the palette texture T_Treadmill_Starter.png
#   SM_Treadmill_Starter_Belt  the running belt, its own mesh + tiling texture T_Treadmill_Belt.png
# The belt is separate so Studio can scroll its texture (Texture on the Top face, OffsetStudsV animated).
# In Blender the belt texture scrolls with the timeline (driver on the Mapping node) as a preview.
# New tiers: copy this file, change TIER and PALETTE (the shape stays the same, only the palette image changes).
import bpy, bmesh, math, os
from mathutils import Vector, Matrix, Euler

TIER = "Starter"
OUT = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Treadmill_" + TIER
NAME = "SM_Treadmill_" + TIER
BELT_NAME = NAME + "_Belt"
PAL_FILE = "T_Treadmill_" + TIER + ".png"
BELT_FILE = "T_Treadmill_Belt.png"   # shared by every tier

# Frame palette (sRGB). Swap these per tier.
PALETTE = {
    'frame':  (190, 30, 40),    # candy red body
    'trim':   (235, 235, 240),  # snow white trim / stripes
    'dark':   (40, 42, 48),     # deck, feet, bezel
    'metal':  (150, 156, 168),  # roller hubs
    'screen': (80, 200, 255),   # ice-blue screen
    'gold':   (255, 190, 40),   # badge, star, button
    'green':  (30, 150, 70),    # button
    'grip':   (60, 60, 66),     # handrail grips
}
KEYS = list(PALETTE)

# Belt (studs). Top surface is where the player runs.
BELT_W, BELT_L, BELT_TOP, BELT_T = 2.6, 6.0, 0.70, 0.12
BELT_TILE = 2.0          # studs of belt length per texture tile (= StudsPerTileV in Studio)
PREVIEW_SPEED = 8.0      # studs/s for the Blender preview

# ---------------------------------------------------------------- geometry helpers
bm = bmesh.new()
cl = bm.faces.layers.int.new('col')

def _add(t, color):
    idx = KEYS.index(color)
    vm = {v: bm.verts.new(v.co) for v in t.verts}
    for f in t.faces:
        nf = bm.faces.new([vm[v] for v in f.verts])
        nf[cl] = idx
    t.free()

def _place(t, c, rot):
    m = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
    bmesh.ops.transform(t, matrix=Matrix.Translation(Vector(c)) @ m, verts=t.verts)

def box(color, c, s, rot=(0, 0, 0), bev=0.04):
    t = bmesh.new()
    bmesh.ops.create_cube(t, size=1.0)
    bmesh.ops.scale(t, vec=Vector(s), verts=t.verts)
    b = min(bev, min(s) * 0.3)
    if b > 0:
        bmesh.ops.bevel(t, geom=list(t.verts) + list(t.edges), offset=b, segments=1, affect='EDGES', profile=0.5)
    _place(t, c, rot)
    _add(t, color)

def cyl(color, c, r, depth, axis='Z', rot=(0, 0, 0), segs=12):
    t = bmesh.new()
    bmesh.ops.create_cone(t, cap_ends=True, cap_tris=False, segments=segs, radius1=r, radius2=r, depth=depth)
    if axis == 'X':
        bmesh.ops.rotate(t, cent=Vector(), matrix=Matrix.Rotation(math.radians(90), 4, 'Y'), verts=t.verts)
    elif axis == 'Y':
        bmesh.ops.rotate(t, cent=Vector(), matrix=Matrix.Rotation(math.radians(-90), 4, 'X'), verts=t.verts)
    _place(t, c, rot)
    _add(t, color)

def star(color, c, R, r, depth):
    """5-point star standing in the XZ plane (faces -Y / +Y), built as a fan so it triangulates cleanly."""
    t = bmesh.new()
    pts = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        rad = R if i % 2 == 0 else r
        pts.append((rad * math.cos(a), rad * math.sin(a)))
    for y, sgn in ((-depth / 2, 1), (depth / 2, -1)):
        cen = t.verts.new((0, y, 0))
        ring = [t.verts.new((x, y, z)) for x, z in pts]
        for i in range(10):
            a, b = ring[i], ring[(i + 1) % 10]
            t.faces.new((cen, a, b) if sgn > 0 else (cen, b, a))
        if y < 0:
            front = ring
        else:
            back = ring
    for i in range(10):
        j = (i + 1) % 10
        t.faces.new((front[i], back[i], back[j], front[j]))
    bmesh.ops.recalc_face_normals(t, faces=t.faces)
    _place(t, c, (0, 0, 0))
    _add(t, color)

# ---------------------------------------------------------------- frame
RX, RW = 1.55, 0.5                       # side rail centre x, width
# deck under the belt
box('dark', (0, 0, 0.35), (2.5, 6.0, 0.5))
# rollers (belt wraps them) + metal hubs
for y in (-BELT_L / 2, BELT_L / 2):
    cyl('dark', (0, y, BELT_TOP - 0.30), 0.30, BELT_W + 0.1, axis='X', segs=14)
    for x in (-(BELT_W / 2 + 0.07), BELT_W / 2 + 0.07):
        cyl('metal', (x, y, BELT_TOP - 0.30), 0.17, 0.05, axis='X', segs=10)
# side rails (foot rests) with white top trim
for sx in (-1, 1):
    box('frame', (sx * RX, -0.1, 0.45), (RW, 7.0, 0.70))
    box('trim', (sx * RX, -0.1, 0.83), (RW + 0.04, 7.02, 0.08), bev=0.02)
    for y in (-3.1, 3.1):
        box('dark', (sx * RX, y, 0.06), (0.42, 0.42, 0.14), bev=0.03)   # feet
# rear bumper
box('dark', (0, 3.45, 0.22), (3.6, 0.22, 0.26))
# motor hood at the front, white top band, gold badge
box('frame', (0, -3.85, 0.60), (3.6, 1.1, 1.0), bev=0.08)
box('trim', (0, -3.85, 1.12), (3.62, 1.12, 0.08), bev=0.02)
cyl('gold', (0, -4.42, 0.62), 0.24, 0.06, axis='Y', segs=12)

# candy-cane uprights, leaning 12 deg back toward the runner
LEAN = 12.0
d = Vector((0, math.sin(math.radians(LEAN)), math.cos(math.radians(LEAN))))
SEG, NSEG = 0.35, 8
for sx in (-1, 1):
    base = Vector((sx * 1.6, -3.95, 1.1))
    for k in range(NSEG):
        c = base + d * (SEG * (k + 0.5))
        box('frame' if k % 2 == 0 else 'trim', c, (0.30, 0.30, SEG + 0.005), rot=(-LEAN, 0, 0), bev=0)
top = Vector((0, -3.95, 1.1)) + d * (SEG * NSEG)      # top of the uprights (x = 0)

# handrails: from the uprights back along the sides, dark grip at the end, gold end cap
HR_Z = 3.2
s_hr = (HR_Z - 1.1) / d.z
hr_y0 = -3.95 + d.y * s_hr
for sx in (-1, 1):
    box('trim', (sx * 1.6, (hr_y0 - 1.5) / 2, HR_Z), (0.22, -1.5 - hr_y0, 0.22), bev=0.03)
    box('grip', (sx * 1.6, -2.05, HR_Z), (0.29, 1.1, 0.29), bev=0.04)
    cyl('gold', (sx * 1.6, -1.47, HR_Z), 0.16, 0.08, axis='Y', segs=10)

# console: red panel tilted toward the runner, dark bezel, ice-blue screen, two buttons
TILT = -35.0
n = Vector((0, -math.sin(math.radians(TILT)), math.cos(math.radians(TILT))))   # panel normal (up + toward runner)
py = Vector((0, math.cos(math.radians(TILT)), math.sin(math.radians(TILT))))   # panel "up the slope" axis
pc = Vector((0, top.y + 0.05, top.z + 0.12))
box('frame', pc, (3.7, 1.05, 0.24), rot=(TILT, 0, 0), bev=0.06)
box('dark', pc + n * 0.13, (2.3, 0.72, 0.05), rot=(TILT, 0, 0), bev=0.02)
box('screen', pc + n * 0.16, (2.05, 0.52, 0.04), rot=(TILT, 0, 0), bev=0.0)
cyl('green', pc + n * 0.14 + Vector((-1.45, 0, 0)), 0.14, 0.08, rot=(TILT, 0, 0), segs=10)
cyl('gold', pc + n * 0.14 + Vector((1.45, 0, 0)), 0.14, 0.08, rot=(TILT, 0, 0), segs=10)
# gold star on top of the console
star('gold', pc - py * 0.35 + Vector((0, 0, 0.62)), 0.38, 0.16, 0.12)

# ---------------------------------------------------------------- belt (separate mesh)
bb = bmesh.new()
bmesh.ops.create_cube(bb, size=1.0)
bmesh.ops.scale(bb, vec=Vector((BELT_W, BELT_L, BELT_T)), verts=bb.verts)
bmesh.ops.translate(bb, vec=Vector((0, 0, BELT_TOP - BELT_T / 2)), verts=bb.verts)

# ---------------------------------------------------------------- centre + ground both meshes
xs = [v.co.x for v in bm.verts]; ys = [v.co.y for v in bm.verts]
zs = [v.co.z for v in bm.verts] + [v.co.z for v in bb.verts]
off = Vector((-(min(xs) + max(xs)) / 2, -(min(ys) + max(ys)) / 2, -min(zs)))
bmesh.ops.translate(bm, vec=off, verts=bm.verts)
bmesh.ops.translate(bb, vec=off, verts=bb.verts)
for b in (bm, bb):
    bmesh.ops.recalc_face_normals(b, faces=b.faces)
    bmesh.ops.triangulate(b, faces=b.faces)

# ---------------------------------------------------------------- textures
def _lin(c):
    s = c / 255
    return ((s + 0.055) / 1.055) ** 2.4 if s > 0.04045 else s / 12.92

def save_image(name, size, pixel_fn):
    img = bpy.data.images.get(name)
    if img: bpy.data.images.remove(img)
    img = bpy.data.images.new(name, size, size, alpha=False)
    px = [0.0] * (size * size * 4)
    for yy in range(size):
        for xx in range(size):
            r, g, b = pixel_fn(xx, yy)
            i = (yy * size + xx) * 4
            px[i:i + 4] = (r / 255, g / 255, b / 255, 1.0)
    img.pixels = px
    img.filepath_raw = os.path.join(OUT, name)
    img.file_format = 'PNG'
    img.save()
    return img

GRID = 4
def pal_px(x, y):
    i = (y // 64) * GRID + (x // 64)
    return PALETTE[KEYS[i]] if i < len(KEYS) else (255, 0, 255)

def belt_px(x, y):
    # 256 px = BELT_TILE studs along V; slats every 64 px (0.5 stud), dashed white edges show the motion
    p = y % 64
    if x < 10 or x >= 246:
        return (220, 222, 228) if p < 32 else (48, 50, 57)
    if p < 4:
        return (82, 86, 96)
    if p >= 56:
        return (26, 27, 31)
    return (48, 50, 57)

os.makedirs(OUT, exist_ok=True)
pal_img = save_image(PAL_FILE, 256, pal_px)
belt_img = save_image(BELT_FILE, 256, belt_px)

# ---------------------------------------------------------------- UVs
uv = bm.loops.layers.uv.new('UVMap')
for f in bm.faces:
    i = f[cl]
    u, v = ((i % GRID) + 0.5) / GRID, ((i // GRID) + 0.5) / GRID
    for l in f.loops:
        l[uv].uv = (u, v)
buv = bb.loops.layers.uv.new('UVMap')
xmin = min(v.co.x for v in bb.verts); ymin = min(v.co.y for v in bb.verts)
for f in bb.faces:
    for l in f.loops:
        co = l.vert.co
        l[buv].uv = ((co.x - xmin) / BELT_W, (co.y - ymin) / BELT_TILE)

# ---------------------------------------------------------------- objects + materials
col = bpy.data.collections.get("Treadmill_" + TIER) or bpy.data.collections.new("Treadmill_" + TIER)
if col.name not in bpy.context.scene.collection.children:
    bpy.context.scene.collection.children.link(col)
for o in list(col.objects):
    bpy.data.objects.remove(o, do_unlink=True)

def make_obj(name, b, img, closest, scroll=False):
    me = bpy.data.meshes.get(name)
    if me: bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(name)
    b.to_mesh(me); b.free()
    mname = 'M_' + name[3:]
    mat = bpy.data.materials.get(mname)
    if mat: bpy.data.materials.remove(mat)
    mat = bpy.data.materials.new(mname)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(nn for nn in nt.nodes if nn.type == 'BSDF_PRINCIPLED')
    bsdf.inputs['Roughness'].default_value = 0.5
    tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img
    tex.interpolation = 'Closest' if closest else 'Linear'
    nt.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
    if scroll:
        tc = nt.nodes.new('ShaderNodeTexCoord')
        mp = nt.nodes.new('ShaderNodeMapping')
        nt.links.new(tc.outputs['UV'], mp.inputs['Vector'])
        nt.links.new(mp.outputs['Vector'], tex.inputs['Vector'])
        fc = mp.inputs['Location'].driver_add('default_value', 1)
        fps = bpy.context.scene.render.fps
        # belt top moves toward +Y (backwards under the runner's feet)
        fc.driver.expression = '-frame * %f' % (PREVIEW_SPEED / BELT_TILE / fps)
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    col.objects.link(ob)
    return ob

frame_ob = make_obj(NAME, bm, pal_img, closest=True)
belt_ob = make_obj(BELT_NAME, bb, belt_img, closest=False, scroll=True)

sc = bpy.context.scene
sc.frame_start, sc.frame_end = 1, int(sc.render.fps * BELT_TILE / PREVIEW_SPEED * 4)   # 4 tiles = seamless loop

tris = {o.name: len(o.data.polygons) for o in (frame_ob, belt_ob)}
allv = [frame_ob.matrix_world @ v.co for v in frame_ob.data.vertices]
bz = max(v.co.z for v in belt_ob.data.vertices)
print('built', tris, 'total', sum(tris.values()), 'tris')
print('size', [round(max(c[i] for c in allv) - min(c[i] for c in allv), 2) for i in range(3)], 'belt top z', round(bz, 3))
