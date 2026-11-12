# Themed treadmill builder (Steal a Present!).
# Same shape, size and belt as the Starter (Assets/Treadmill_Starter/build_treadmill.py) + theme decorations
# + glow ("VFX") meshes that become Neon MeshParts in Studio.
#
# Run in Blender (it starts a NEW EMPTY FILE, then saves it as the theme's .blend):
#   exec(open(r"<this file>").read(), {"THEME": "Lava", "__name__": "__main__"})
# Output in Assets/Treadmill_<Theme>/:
#   SM_Treadmill_<Theme>.fbx / .blend   meshes: SM_Treadmill_<Theme> (frame, palette texture),
#                                        SM_Treadmill_<Theme>_Belt (scrolling belt), SM_Treadmill_<Theme>_Glow1/_Glow2 (Neon)
#   T_Treadmill_<Theme>.png             frame palette (4x4 cells of 64 px)
#   T_Treadmill_Belt_<Theme>.png        belt tile (2 studs per tile, same layout as the Starter belt)
#   Render_Treadmill_<Theme>.png        transparent shop render
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix, Euler

THEME = globals().get("THEME", "Lava")
SAVE = globals().get("SAVE", True)
ROOT = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets"
OUT = os.path.join(ROOT, "Treadmill_" + THEME)
NAME = "SM_Treadmill_" + THEME
KEYS = ['frame', 'trim', 'dark', 'metal', 'screen', 'gold', 'green', 'grip', 'acc1', 'acc2', 'acc3', 'acc4']

# ---------------------------------------------------------------- themes
# pal: frame palette (sRGB). up: the two upright stripe colours (a 'glow' key makes that stripe Neon).
# glow1/glow2: Neon colours (Studio: Material Neon, Color = this). belt: belt tile colours.
# particles: suggested Studio ParticleEmitters for the VFX.
THEMES = {
    "Candy": dict(
        pal=dict(frame=(255,130,190), trim=(250,245,245), dark=(105,55,35), metal=(235,200,225), screen=(120,225,255),
                 gold=(255,215,70), green=(120,215,110), grip=(140,75,45), acc1=(225,35,75), acc2=(255,250,250),
                 acc3=(110,190,255), acc4=(140,225,80)),
        up=('acc1', 'trim'), glow1=(255,90,200), glow2=None,
        belt=dict(base=(95,50,32), hi=(130,75,50), lo=(70,35,20), ea=(255,150,200), eb=(95,50,32)),
        particles="pastel sparkles around the lollipops + sprinkles falling off the rails"),
    "Ocean": dict(
        pal=dict(frame=(25,120,175), trim=(240,215,160), dark=(15,50,80), metal=(175,200,215), screen=(90,230,220),
                 gold=(255,195,80), green=(255,115,90), grip=(20,70,100), acc1=(255,105,90), acc2=(255,165,110),
                 acc3=(45,170,95), acc4=(255,230,215)),
        up=('frame', 'trim'), glow1=(80,230,255), glow2=(190,245,255),
        belt=dict(base=(20,55,90), hi=(40,85,125), lo=(12,35,60), ea=(240,215,160), eb=(20,55,90)),
        particles="bubbles rising from the seaweed and coral"),
    "Ice": dict(
        pal=dict(frame=(110,180,235), trim=(245,250,255), dark=(35,65,105), metal=(200,220,240), screen=(180,240,255),
                 gold=(215,235,255), green=(90,200,255), grip=(55,95,145), acc1=(160,220,255), acc2=(225,245,255),
                 acc3=(90,160,230), acc4=(250,252,255)),
        up=('acc3', 'trim'), glow1=(120,220,255), glow2=(190,245,255),
        belt=dict(base=(40,60,95), hi=(70,100,140), lo=(25,40,70), ea=(180,235,255), eb=(40,60,95)),
        particles="snowflakes drifting down + frost sparkles on the crystals"),
    "Toxic": dict(
        pal=dict(frame=(60,66,60), trim=(240,195,20), dark=(25,26,25), metal=(120,125,118), screen=(120,255,60),
                 gold=(240,195,20), green=(120,255,60), grip=(32,32,32), acc1=(220,180,20), acc2=(25,25,25),
                 acc3=(100,220,50), acc4=(140,80,40)),
        up=('trim', 'acc2'), glow1=(110,255,40), glow2=(140,255,60),
        belt=dict(base=(40,42,40), hi=(65,68,64), lo=(22,22,22), ea=(240,195,20), eb=(25,25,25)),
        particles="green bubbles popping out of the barrels + thin green smoke"),
    "Lava": dict(
        pal=dict(frame=(50,38,36), trim=(95,62,50), dark=(26,20,20), metal=(85,72,70), screen=(255,120,30),
                 gold=(255,140,30), green=(255,60,20), grip=(32,26,26), acc1=(70,55,50), acc2=(110,45,28),
                 acc3=(40,30,30), acc4=(255,140,30)),
        up=('frame', 'glow1'), glow1=(255,100,15), glow2=(255,200,60),
        belt=dict(base=(35,28,27), hi=(60,48,45), lo=(20,15,15), ea=(255,110,20), eb=(35,28,27)),
        particles="embers rising from the volcano and cracks + dark smoke from the crater"),
    "Gold": dict(
        pal=dict(frame=(225,165,25), trim=(255,248,230), dark=(70,45,20), metal=(255,220,120), screen=(170,235,255),
                 gold=(255,210,70), green=(220,35,55), grip=(125,20,35), acc1=(220,30,55), acc2=(40,200,100),
                 acc3=(50,110,240), acc4=(200,240,255)),
        up=('gold', 'trim'), glow1=(255,215,80), glow2=(200,245,255),
        belt=dict(base=(110,20,35), hi=(150,40,55), lo=(70,10,20), ea=(255,210,70), eb=(110,20,35)),
        particles="gold glints on the crown and gems + occasional coin sparkle"),
    "Hacker": dict(
        pal=dict(frame=(22,24,26), trim=(50,55,60), dark=(10,10,12), metal=(75,80,85), screen=(30,255,90),
                 gold=(30,255,90), green=(30,255,90), grip=(30,32,35), acc1=(35,38,42), acc2=(65,70,76),
                 acc3=(20,22,24), acc4=(90,95,100)),
        up=('frame', 'trim'), glow1=(40,255,100), glow2=(255,50,50),
        belt=dict(base=(18,20,20), hi=(35,40,38), lo=(8,8,8), ea=(40,255,100), eb=(18,20,20)),
        particles="green 0/1 squares falling like code from the monitor and towers"),
    "Cyberpunk": dict(
        pal=dict(frame=(45,22,70), trim=(25,22,35), dark=(12,10,18), metal=(95,90,115), screen=(0,235,255),
                 gold=(255,225,0), green=(255,40,200), grip=(25,20,35), acc1=(65,40,95), acc2=(255,225,0),
                 acc3=(30,25,45), acc4=(120,100,150)),
        up=('trim', 'glow2'), glow1=(255,40,200), glow2=(0,230,255),
        belt=dict(base=(25,18,35), hi=(50,38,70), lo=(12,10,18), ea=(0,230,255), eb=(255,40,200)),
        particles="cyan and magenta sparks + a faint scanline glow around the hex sign"),
    "Cosmic": dict(
        pal=dict(frame=(45,22,95), trim=(125,85,220), dark=(14,10,32), metal=(150,140,200), screen=(180,120,255),
                 gold=(255,220,120), green=(80,200,255), grip=(28,18,55), acc1=(235,125,60), acc2=(255,210,150),
                 acc3=(205,205,225), acc4=(95,65,205)),
        up=('frame', 'acc4'), glow1=(255,240,170), glow2=(170,120,255),
        belt=dict(base=(16,12,38), hi=(40,30,80), lo=(8,6,20), ea=(200,160,255), eb=(16,12,38), specks=True),
        particles="twinkling stardust around the planet + slow purple nebula wisps"),
}
T = THEMES[THEME]
PALETTE = T['pal']

# Belt (studs), identical to the Starter
BELT_W, BELT_L, BELT_TOP, BELT_T = 2.6, 6.0, 0.70, 0.12
BELT_TILE = 2.0
PREVIEW_SPEED = 8.0

# ---------------------------------------------------------------- fresh file
if SAVE:
    bpy.ops.wm.read_homefile(use_empty=True)

# ---------------------------------------------------------------- geometry helpers
bm = bmesh.new()
cl = bm.faces.layers.int.new('col')
glows = {}

def _add(t, color):
    if color.startswith('glow'):
        g = glows.get(color)
        if g is None:
            g = glows[color] = bmesh.new()
        vm = {v: g.verts.new(v.co) for v in t.verts}
        for f in t.faces:
            g.faces.new([vm[v] for v in f.verts])
    else:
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

def cone(color, c, r1, r2, depth, rot=(0, 0, 0), segs=8):
    """Along +Z: radius r1 at the bottom, r2 at the top (0 = point)."""
    t = bmesh.new()
    bmesh.ops.create_cone(t, cap_ends=True, cap_tris=True, segments=segs, radius1=r1, radius2=r2, depth=depth)
    _place(t, c, rot)
    _add(t, color)

def ball(color, c, r, sub=1, scale=(1, 1, 1)):
    t = bmesh.new()
    bmesh.ops.create_icosphere(t, subdivisions=sub, radius=r)
    bmesh.ops.scale(t, vec=Vector(scale), verts=t.verts)
    _place(t, c, (0, 0, 0))
    _add(t, color)

def gem(color, c, r, h, rot=(0, 0, 0), segs=6):
    """Cut-gem shape: short crown on top (+Z), long pavilion point below."""
    t = bmesh.new()
    top = t.verts.new((0, 0, h * 0.35)); bot = t.verts.new((0, 0, -h * 0.65))
    ring = [t.verts.new((r * math.cos(2 * math.pi * i / segs), r * math.sin(2 * math.pi * i / segs), 0)) for i in range(segs)]
    for i in range(segs):
        j = (i + 1) % segs
        t.faces.new((top, ring[i], ring[j]))
        t.faces.new((bot, ring[j], ring[i]))
    bmesh.ops.recalc_face_normals(t, faces=t.faces)
    _place(t, c, rot)
    _add(t, color)

def ring(color, c, r_in, r_out, th, rot=(0, 0, 0), segs=20):
    t = bmesh.new()
    ang = [2 * math.pi * i / segs for i in range(segs)]
    ov = [[t.verts.new((r_out * math.cos(a), r_out * math.sin(a), z)) for a in ang] for z in (-th / 2, th / 2)]
    iv = [[t.verts.new((r_in * math.cos(a), r_in * math.sin(a), z)) for a in ang] for z in (-th / 2, th / 2)]
    for i in range(segs):
        j = (i + 1) % segs
        t.faces.new((ov[1][i], ov[1][j], iv[1][j], iv[1][i]))
        t.faces.new((ov[0][j], ov[0][i], iv[0][i], iv[0][j]))
        t.faces.new((ov[0][i], ov[0][j], ov[1][j], ov[1][i]))
        t.faces.new((iv[0][j], iv[0][i], iv[1][i], iv[1][j]))
    bmesh.ops.recalc_face_normals(t, faces=t.faces)
    _place(t, c, rot)
    _add(t, color)

def star(color, c, R, r, depth):
    """5-point star standing in the XZ plane (faces -Y / +Y)."""
    t = bmesh.new()
    pts = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        rad = R if i % 2 == 0 else r
        pts.append((rad * math.cos(a), rad * math.sin(a)))
    rings = []
    for y, sgn in ((-depth / 2, 1), (depth / 2, -1)):
        cen = t.verts.new((0, y, 0))
        rg = [t.verts.new((x, y, z)) for x, z in pts]
        for i in range(10):
            a, b = rg[i], rg[(i + 1) % 10]
            t.faces.new((cen, a, b) if sgn > 0 else (cen, b, a))
        rings.append(rg)
    for i in range(10):
        j = (i + 1) % 10
        t.faces.new((rings[0][i], rings[1][i], rings[1][j], rings[0][j]))
    bmesh.ops.recalc_face_normals(t, faces=t.faces)
    _place(t, c, (0, 0, 0))
    _add(t, color)

# ---------------------------------------------------------------- base frame (identical to the Starter)
RX, RW = 1.55, 0.5
box('dark', (0, 0, 0.35), (2.5, 6.0, 0.5))
for y in (-BELT_L / 2, BELT_L / 2):
    cyl('dark', (0, y, BELT_TOP - 0.30), 0.30, BELT_W + 0.1, axis='X', segs=14)
    for x in (-(BELT_W / 2 + 0.07), BELT_W / 2 + 0.07):
        cyl('metal', (x, y, BELT_TOP - 0.30), 0.17, 0.05, axis='X', segs=10)
for sx in (-1, 1):
    box('frame', (sx * RX, -0.1, 0.45), (RW, 7.0, 0.70))
    box('trim', (sx * RX, -0.1, 0.83), (RW + 0.04, 7.02, 0.08), bev=0.02)
    for y in (-3.1, 3.1):
        box('dark', (sx * RX, y, 0.06), (0.42, 0.42, 0.14), bev=0.03)
box('dark', (0, 3.45, 0.22), (3.6, 0.22, 0.26))
box('frame', (0, -3.85, 0.60), (3.6, 1.1, 1.0), bev=0.08)
box('trim', (0, -3.85, 1.12), (3.62, 1.12, 0.08), bev=0.02)
cyl('gold', (0, -4.42, 0.62), 0.24, 0.06, axis='Y', segs=12)

LEAN = 12.0
d = Vector((0, math.sin(math.radians(LEAN)), math.cos(math.radians(LEAN))))
SEG, NSEG = 0.35, 8
UP_A, UP_B = T['up']
for sx in (-1, 1):
    base = Vector((sx * 1.6, -3.95, 1.1))
    for k in range(NSEG):
        c = base + d * (SEG * (k + 0.5))
        box(UP_A if k % 2 == 0 else UP_B, c, (0.30, 0.30, SEG + 0.005), rot=(-LEAN, 0, 0), bev=0)
top = Vector((0, -3.95, 1.1)) + d * (SEG * NSEG)

HR_Z = 3.2
s_hr = (HR_Z - 1.1) / d.z
hr_y0 = -3.95 + d.y * s_hr
for sx in (-1, 1):
    box('trim', (sx * 1.6, (hr_y0 - 1.5) / 2, HR_Z), (0.22, -1.5 - hr_y0, 0.22), bev=0.03)
    box('grip', (sx * 1.6, -2.05, HR_Z), (0.29, 1.1, 0.29), bev=0.04)
    cyl('gold', (sx * 1.6, -1.47, HR_Z), 0.16, 0.08, axis='Y', segs=10)

TILT = -35.0
n = Vector((0, -math.sin(math.radians(TILT)), math.cos(math.radians(TILT))))
py = Vector((0, math.cos(math.radians(TILT)), math.sin(math.radians(TILT))))
pc = Vector((0, top.y + 0.05, top.z + 0.12))
box('frame', pc, (3.7, 1.05, 0.24), rot=(TILT, 0, 0), bev=0.06)
box('dark', pc + n * 0.13, (2.3, 0.72, 0.05), rot=(TILT, 0, 0), bev=0.02)
box('screen', pc + n * 0.16, (2.05, 0.52, 0.04), rot=(TILT, 0, 0), bev=0.0)
cyl('green', pc + n * 0.14 + Vector((-1.45, 0, 0)), 0.14, 0.08, rot=(TILT, 0, 0), segs=10)
cyl('gold', pc + n * 0.14 + Vector((1.45, 0, 0)), 0.14, 0.08, rot=(TILT, 0, 0), segs=10)
TOP_C = pc - py * 0.35 + Vector((0, 0, 0.62))   # where the Starter's star sits; themes put their topper here

# belt (separate mesh)
bb = bmesh.new()
bmesh.ops.create_cube(bb, size=1.0)
bmesh.ops.scale(bb, vec=Vector((BELT_W, BELT_L, BELT_T)), verts=bb.verts)
bmesh.ops.translate(bb, vec=Vector((0, 0, BELT_TOP - BELT_T / 2)), verts=bb.verts)

# centring offset from the base frame only, so every theme lines up with the Starter
xs = [v.co.x for v in bm.verts]; ys = [v.co.y for v in bm.verts]
zs = [v.co.z for v in bm.verts] + [v.co.z for v in bb.verts]
OFF = Vector((-(min(xs) + max(xs)) / 2, -(min(ys) + max(ys)) / 2, -min(zs)))

# ---------------------------------------------------------------- theme decorations
# Useful spots (pre-offset): hood top z 1.16 (y -4.4..-3.3, keep |x| < 1.3), rail tops z 0.87 at x +-1.55,
# rail outer faces x +-1.80 (z 0.1..0.8), rear corners y ~3.05, topper at TOP_C. Footprint |x| <= 1.85.
def rail_glow(color):
    for sx in (-1, 1):
        box(color, (sx * 1.815, -0.1, 0.35), (0.03, 6.4, 0.08), bev=0)

def hood_glow(color):
    box(color, (0, -4.415, 0.98), (2.6, 0.03, 0.06), bev=0)

def acc_Candy():
    rail_glow('glow1'); hood_glow('glow1')
    for i, x in enumerate((-1.05, -0.35, 0.35, 1.05)):            # gumdrops
        cone(('acc1', 'acc3', 'acc4', 'gold')[i], (x, -3.9, 1.16 + 0.14), 0.2, 0.09, 0.28, segs=8)
    random.seed(1)
    for sx in (-1, 1):                                               # frosting drips
        for k in range(9):
            L = random.uniform(0.12, 0.3)
            box('trim', (sx * 1.81, -3.2 + k * 0.75, 0.79 - L / 2), (0.04, 0.22, L), bev=0.01)
    for sx in (-1, 1):                                               # lollipops on the rear corners
        cyl('trim', (sx * 1.55, 3.05, 1.32), 0.05, 0.9, segs=8)
        cyl('acc1', (sx * 1.55, 3.05, 1.85), 0.34, 0.12, axis='X', segs=14)
        for side in (-1, 1):
            cyl('trim', (sx * 1.55 + side * 0.065, 3.05, 1.85), 0.24, 0.01, axis='X', segs=14)
            cyl('acc3', (sx * 1.55 + side * 0.072, 3.05, 1.85), 0.12, 0.01, axis='X', segs=12)
    # topper: big swirl lollipop
    cyl('trim', TOP_C - Vector((0, 0, 0.42)), 0.05, 0.5, segs=8)
    for r, dpt, c in ((0.44, 0.10, 'acc1'), (0.34, 0.12, 'trim'), (0.24, 0.14, 'acc3'), (0.13, 0.16, 'trim')):
        cyl(c, TOP_C, r, dpt, axis='Y', segs=16)

def acc_Ocean():
    rail_glow('glow1'); hood_glow('glow1')
    def coral(x, y, z, s, c):
        cyl(c, (x, y, z + 0.25 * s), 0.07 * s, 0.5 * s, segs=6)
        cyl(c, (x + 0.11 * s, y, z + 0.42 * s), 0.055 * s, 0.35 * s, rot=(0, 35, 0), segs=6)
        cyl(c, (x - 0.11 * s, y, z + 0.48 * s), 0.055 * s, 0.3 * s, rot=(0, -35, 0), segs=6)
        cyl(c, (x, y + 0.08 * s, z + 0.38 * s), 0.05 * s, 0.28 * s, rot=(-35, 0, 0), segs=6)
    coral(-0.9, -3.9, 1.16, 1.3, 'acc1'); coral(0.9, -3.85, 1.16, 1.0, 'acc2')
    cone('acc4', (0, -3.9, 1.26), 0.28, 0.0, 0.2, segs=8)          # shell
    for sx in (-1, 1):                                               # seaweed on the rear corners
        for k in range(5):
            box('acc3', (sx * 1.55 + (0.06 if k % 2 else -0.06), 3.05, 0.87 + 0.17 + k * 0.3), (0.12, 0.08, 0.34),
                rot=(0, 15 if k % 2 else -15, 0), bev=0)
    for (x, y, z, r) in [(-1.55, 2.6, 1.6, 0.1), (-1.5, 2.45, 2.0, 0.07), (-1.58, 2.7, 2.35, 0.05),
                         (1.55, 2.7, 1.8, 0.09), (1.5, 2.5, 2.25, 0.06), (0.55, -3.9, 1.75, 0.08),
                         (-0.35, -4.0, 1.95, 0.06), (0.2, -3.8, 2.25, 0.05)]:
        ball('glow2', (x, y, z), r, sub=1)                          # glowing bubbles
    star('acc1', TOP_C, 0.42, 0.18, 0.14)                            # starfish topper
    ball('glow2', TOP_C + Vector((0.42, 0, 0.3)), 0.07, sub=1)
    ball('glow2', TOP_C + Vector((0.55, 0, 0.5)), 0.05, sub=1)

def acc_Ice():
    rail_glow('glow1'); hood_glow('glow1')
    for sx in (-1, 1):                                               # crystal clusters, rear corners
        cone('acc1', (sx * 1.55, 3.05, 0.87 + 0.35), 0.16, 0, 0.7, segs=6)
        cone('acc2', (sx * 1.45, 3.2, 0.87 + 0.2), 0.11, 0, 0.45, rot=(20, -sx * 20, 0), segs=6)
        cone('acc3', (sx * 1.6, 2.85, 0.87 + 0.18), 0.1, 0, 0.4, rot=(-25, 0, 0), segs=6)
    for sx in (-1, 1):                                               # icicles under the handrails
        for k, y in enumerate((-3.15, -2.8, -2.45, -2.1, -1.75)):
            L = 0.25 + 0.12 * ((k * 7) % 3)
            cone('acc1', (sx * 1.6, y, HR_Z - 0.11 - L / 2), 0.06, 0, L, rot=(180, 0, 0), segs=5)
    box('acc4', (0, -3.85, 1.2), (2.8, 0.95, 0.1), bev=0.04)        # snow cap
    for x, h in ((-0.75, 0.5), (0, 0.7), (0.75, 0.45)):
        cone('acc1', (x, -3.85, 1.25 + h / 2), 0.13, 0, h, segs=6)
    cone('glow2', TOP_C + Vector((0, 0, -0.08)), 0.2, 0, 0.9, segs=6)   # glowing crystal topper
    cone('acc1', TOP_C + Vector((-0.22, 0, -0.2)), 0.13, 0, 0.55, rot=(0, -25, 0), segs=6)
    cone('acc2', TOP_C + Vector((0.22, 0, -0.22)), 0.12, 0, 0.5, rot=(0, 25, 0), segs=6)

def acc_Toxic():
    rail_glow('glow1')
    for sx in (-1, 1):                                               # barrels, rear corners
        c = Vector((sx * 1.52, 3.0, 0.87 + 0.36))
        cyl('acc1', c, 0.3, 0.72, segs=12)
        for dz in (-0.2, 0.2):
            cyl('acc2', c + Vector((0, 0, dz)), 0.31, 0.06, segs=12)
        cyl('glow2', c + Vector((0, 0, 0.37)), 0.24, 0.03, segs=12)
        box('glow2', (c.x, c.y - 0.305, c.z + 0.2), (0.1, 0.03, 0.32), bev=0)
    box('glow2', (0, -3.85, 1.175), (1.6, 0.7, 0.03), bev=0)        # slime puddle + drips over the hood
    for x, L in ((-0.6, 0.35), (-0.1, 0.55), (0.45, 0.25)):
        box('glow2', (x, -4.415, 1.1 - L / 2), (0.12, 0.03, L), bev=0)
    for i in range(8):                                               # hazard band
        box('acc2' if i % 2 else 'trim', (-1.4 + i * 0.4, -4.41, 0.3), (0.4, 0.03, 0.22), bev=0)
    cyl('trim', TOP_C, 0.42, 0.1, axis='Y', segs=16)                 # radiation sign topper
    cyl('glow2', TOP_C, 0.47, 0.06, axis='Y', segs=16)
    cyl('acc2', TOP_C, 0.08, 0.14, axis='Y', segs=10)
    for a in (90, 210, 330):
        ar = math.radians(a)
        box('acc2', TOP_C + Vector((0.25 * math.cos(ar), 0, 0.25 * math.sin(ar))), (0.2, 0.13, 0.18), rot=(0, -a, 0), bev=0)

def acc_Lava():
    def zigzag(sx, y0, y1, z, amp):
        y, zz, k = y0, z, 0
        while y < y1:
            dy, dz = 0.45, (amp if k % 2 == 0 else -amp)
            L = math.hypot(dy, dz); ang = math.degrees(math.atan2(dz, dy))
            box('glow1', (sx * 1.815, y + dy / 2, zz + dz / 2), (0.03, L + 0.04, 0.06), rot=(ang, 0, 0), bev=0)
            y += dy; zz += dz; k += 1
    for sx in (-1, 1):
        zigzag(sx, -3.3, 3.1, 0.38, 0.18)                            # lava cracks on the rails
    x, yy, k = -1.2, -3.92, 0                                        # crack across the hood top
    while x < 1.2:
        dx, dy = 0.4, (0.15 if k % 2 == 0 else -0.15)
        L = math.hypot(dx, dy); ang = math.degrees(math.atan2(dy, dx))
        box('glow1', (x + dx / 2, yy + dy / 2, 1.17), (L + 0.05, 0.06, 0.03), rot=(0, 0, ang), bev=0)
        x += dx; yy += dy; k += 1
    ball('acc1', (-0.95, -3.95, 1.3), 0.3, sub=1, scale=(1.2, 0.9, 0.8))    # rocks
    ball('acc2', (0.95, -3.8, 1.27), 0.26, sub=1, scale=(1.1, 1.0, 0.8))
    ball('acc1', (0.6, -4.05, 1.22), 0.16, sub=1)
    for sx in (-1, 1):                                               # horns, rear corners
        cone('dark', (sx * 1.55, 3.1, 0.87 + 0.35), 0.17, 0, 0.7, segs=6)
        cone('acc2', (sx * 1.6, 2.8, 0.87 + 0.2), 0.11, 0, 0.4, rot=(-25, sx * 15, 0), segs=6)
    vc = TOP_C + Vector((0, 0, -0.12))                               # volcano topper
    cone('acc1', vc, 0.5, 0.17, 0.56, segs=8)
    cyl('glow2', vc + Vector((0, 0, 0.29)), 0.15, 0.03, segs=8)
    slope = math.degrees(math.atan2(0.5 - 0.17, 0.56))               # lava streams down the cone sides
    for a in (-60, 60, 120, 240):
        ar = math.radians(a)
        rr = (0.5 + 0.17) / 2 + 0.015
        t_ = Matrix.Rotation(ar, 4, 'Z') @ Matrix.Rotation(math.radians(-slope), 4, 'Y')
        e = t_.to_euler('XYZ')
        box('glow1', vc + Vector((rr * math.cos(ar), rr * math.sin(ar), 0)), (0.03, 0.09, 0.62),
            rot=tuple(math.degrees(v) for v in e), bev=0)

def acc_Gold():
    rail_glow('glow1'); hood_glow('glow1')
    for x, c in ((-1.0, 'acc1'), (-0.5, 'acc2'), (0.5, 'acc3'), (1.0, 'acc1')):   # gems on the hood front
        gem(c, (x, -4.37, 0.62), 0.13, 0.24, rot=(90, 0, 0))
    gem('glow2', (0, -3.85, 1.16 + 0.32), 0.25, 0.55)                # big diamond on the hood
    for sx in (-1, 1):                                               # coin stacks
        for k in range(4):
            cyl('gold', (sx * 1.55, 3.0 + (k % 2) * 0.03, 0.87 + 0.06 + k * 0.11), 0.26, 0.1, segs=12)
    cyl('grip', TOP_C + Vector((0, 0, -0.08)), 0.34, 0.26, segs=10)  # crown topper (velvet inside)
    cyl('gold', TOP_C + Vector((0, 0, -0.15)), 0.38, 0.2, segs=10)
    for i in range(5):
        a = 2 * math.pi * i / 5 + math.pi / 2
        cone('gold', TOP_C + Vector((0.32 * math.cos(a), 0.32 * math.sin(a), 0.12)), 0.1, 0, 0.34, segs=4)
    gem('acc1', TOP_C + Vector((0, -0.4, -0.15)), 0.08, 0.16, rot=(90, 0, 0))
    gem('acc3', TOP_C + Vector((0, 0.4, -0.15)), 0.08, 0.16, rot=(-90, 0, 0))

def acc_Hacker():
    random.seed(7)
    for sx in (-1, 1):                                               # falling code on the rails
        for k in range(14):
            y = -3.2 + k * 0.47; L = random.uniform(0.15, 0.5)
            box('glow1', (sx * 1.815, y, 0.78 - L / 2), (0.03, 0.07, L), bev=0)
            if random.random() < 0.6:
                box('glow1', (sx * 1.815, y, 0.78 - L - 0.1), (0.03, 0.07, 0.06), bev=0)
    for sx in (-1, 1):                                               # server towers with LEDs
        c = Vector((sx * 1.52, 3.0, 0.87 + 0.55))
        box('acc1', c, (0.55, 0.55, 1.1), bev=0.03)
        for k in range(4):
            g = 'glow1' if k % 2 == 0 else 'glow2'
            z = c.z + 0.35 - k * 0.22
            box(g, (c.x, c.y - 0.285, z), (0.3, 0.02, 0.05), bev=0)
            box(g, (c.x, c.y + 0.285, z), (0.3, 0.02, 0.05), bev=0)
            box(g, (sx * 1.802, c.y, z), (0.02, 0.3, 0.05), bev=0)
    box('acc1', (0, -3.9, 1.2), (1.5, 0.5, 0.07), bev=0.02)          # keyboard on the hood
    for r in range(3):
        for k in range(8):
            wasd = (r == 1 and k in (1, 2, 3)) or (r == 0 and k == 2)
            box('glow1' if wasd else 'acc2', (-0.63 + k * 0.18, -4.05 + r * 0.15, 1.25), (0.13, 0.11, 0.05), bev=0)
    box('acc1', TOP_C + Vector((0, 0, -0.05)), (0.95, 0.12, 0.62), bev=0.03)   # monitor topper
    for sy in (-1, 1):
        box('glow1', TOP_C + Vector((0, sy * 0.065, -0.05)), (0.8, 0.02, 0.48), bev=0)
    box('acc1', TOP_C + Vector((0, 0, -0.43)), (0.12, 0.1, 0.18), bev=0)

def acc_Cyberpunk():
    rail_glow('glow1'); hood_glow('glow2')
    for sx in (-1, 1):
        box('glow2', (sx * 1.6, (hr_y0 - 1.5) / 2, HR_Z - 0.12), (0.06, -1.5 - hr_y0, 0.03), bev=0)   # handrail neon
        box('acc1', (sx * 1.15, -3.9, 1.32), (0.08, 0.9, 0.35), rot=(-20, 0, 0), bev=0.02)           # fins
        box('glow1', (sx * 1.15, -3.84, 1.5), (0.1, 0.8, 0.03), rot=(-20, 0, 0), bev=0)
        box('acc1', (sx * 1.55, 3.05, 0.87 + 0.45), (0.3, 0.3, 0.9), bev=0.03)                      # light pylons
        box('glow1', (sx * 1.705, 3.05, 1.32), (0.02, 0.08, 0.7), bev=0)
        box('glow2', (sx * 1.55, 3.205, 1.32), (0.08, 0.02, 0.7), bev=0)
        box('glow2', (sx * 1.55, 3.05, 1.8), (0.32, 0.32, 0.04), bev=0)
    R = 0.44                                                         # hexagon sign topper
    for i in range(6):
        phi = math.radians(30 + 60 * i)
        ctr = TOP_C + Vector((R * math.cos(math.radians(30)) * math.cos(phi), 0, R * math.cos(math.radians(30)) * math.sin(phi)))
        box('glow2', ctr, (R + 0.04, 0.08, 0.07), rot=(0, -(math.degrees(phi) + 90), 0), bev=0)
    cyl('glow1', TOP_C, 0.2, 0.06, axis='Y', rot=(0, 90, 0), segs=3)
    cyl('acc3', TOP_C, 0.36, 0.04, axis='Y', segs=6, rot=(0, 30, 0))

def acc_Cosmic():
    rail_glow('glow2'); hood_glow('glow2')
    ball('acc3', (-0.85, -3.9, 1.38), 0.2, sub=1)                    # moons
    ball('acc4', (0.9, -3.85, 1.32), 0.15, sub=1)
    for sx in (-1, 1):                                               # star posts, rear corners
        cyl('metal', (sx * 1.55, 3.05, 0.87 + 0.4), 0.05, 0.8, segs=6)
        star('glow1', (sx * 1.55, 3.05, 1.85), 0.28, 0.12, 0.1)
    for p in [(-0.3, -4.0, 1.55), (0.35, -3.7, 1.75), (0.05, -3.9, 2.0)]:
        star('glow1', p, 0.1, 0.045, 0.04)
    ball('acc1', TOP_C, 0.3, sub=2)                                  # ringed planet topper
    ring('glow2', TOP_C, 0.38, 0.56, 0.03, rot=(70, 15, 0), segs=24)

globals()['acc_' + THEME]()

for b in [bm, bb] + list(glows.values()):
    bmesh.ops.translate(b, vec=OFF, verts=b.verts)
    bmesh.ops.recalc_face_normals(b, faces=b.faces)
    bmesh.ops.triangulate(b, faces=b.faces)

# ---------------------------------------------------------------- textures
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

B = T['belt']
SPECKS = set()
if B.get('specks'):
    random.seed(11)
    for _ in range(70):
        sx_, sy_ = random.randrange(14, 242), random.randrange(0, 256)
        big = random.random() < 0.3
        for ox in range(2 if big else 1):
            for oy in range(2 if big else 1):
                SPECKS.add((sx_ + ox, (sy_ + oy) % 256))
def belt_px(x, y):
    p = y % 64
    if x < 10 or x >= 246:
        return B['ea'] if p < 32 else B['eb']
    if (x, y) in SPECKS:
        return (235, 230, 255)
    if p < 4:
        return B['hi']
    if p >= 56:
        return B['lo']
    return B['base']

os.makedirs(OUT, exist_ok=True)
pal_img = save_image("T_Treadmill_" + THEME + ".png", 256, pal_px)
belt_img = save_image("T_Treadmill_Belt_" + THEME + ".png", 256, belt_px)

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
for g in glows.values():
    guv = g.loops.layers.uv.new('UVMap')
    for f in g.faces:
        for l in f.loops:
            l[guv].uv = (0.5, 0.5)

# ---------------------------------------------------------------- objects + materials
col = bpy.data.collections.get("Treadmill_" + THEME) or bpy.data.collections.new("Treadmill_" + THEME)
if col.name not in bpy.context.scene.collection.children:
    bpy.context.scene.collection.children.link(col)
for o in list(col.objects):
    bpy.data.objects.remove(o, do_unlink=True)

def _lin(c):
    s = c / 255
    return ((s + 0.055) / 1.055) ** 2.4 if s > 0.04045 else s / 12.92

def new_mesh_obj(name, b, mat):
    me = bpy.data.meshes.get(name)
    if me: bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(name)
    b.to_mesh(me); b.free()
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    col.objects.link(ob)
    return ob

def tex_mat(mname, img, closest, scroll=False):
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
        fc.driver.expression = '-frame * %f' % (PREVIEW_SPEED / BELT_TILE / bpy.context.scene.render.fps)
    return mat

def glow_mat(mname, rgb):
    mat = bpy.data.materials.new(mname)
    mat.use_nodes = True
    bsdf = next(nn for nn in mat.node_tree.nodes if nn.type == 'BSDF_PRINCIPLED')
    lin = tuple(_lin(c) for c in rgb) + (1.0,)
    bsdf.inputs['Base Color'].default_value = lin
    bsdf.inputs['Emission Color'].default_value = lin
    bsdf.inputs['Emission Strength'].default_value = 1.0
    return mat

frame_ob = new_mesh_obj(NAME, bm, tex_mat('M_Treadmill_' + THEME, pal_img, True))
belt_ob = new_mesh_obj(NAME + "_Belt", bb, tex_mat('M_Treadmill_' + THEME + '_Belt', belt_img, False, scroll=True))
glow_obs = []
for gk in sorted(glows):
    rgb = T[gk]
    glow_obs.append(new_mesh_obj(NAME + "_" + gk.capitalize(), glows[gk], glow_mat('M_Treadmill_' + THEME + '_' + gk.capitalize(), rgb)))

sc = bpy.context.scene
sc.frame_start, sc.frame_end = 1, int(sc.render.fps * BELT_TILE / PREVIEW_SPEED * 4)

all_obs = [frame_ob, belt_ob] + glow_obs
tris = {o.name: len(o.data.polygons) for o in all_obs}
pts = [o.matrix_world @ v.co for o in all_obs for v in o.data.vertices]
size = [round(max(p[i] for p in pts) - min(p[i] for p in pts), 2) for i in range(3)]
print(THEME, 'tris', tris, 'total', sum(tris.values()))
print(THEME, 'size', size, 'x', round(min(p.x for p in pts), 2), round(max(p.x for p in pts), 2),
      'y', round(min(p.y for p in pts), 2), round(max(p.y for p in pts), 2),
      'belt top z', round(max(v.co.z for v in belt_ob.data.vertices), 3))
print(THEME, 'glow colours', {o.name: T[k] for o, k in zip(glow_obs, sorted(glows))})

# ---------------------------------------------------------------- export, render, save
if SAVE:
    for o in sc.objects:
        o.select_set(o in all_obs)
    win = bpy.context.window_manager.windows[0]
    with bpy.context.temp_override(window=win, scene=sc, view_layer=sc.view_layers[0], selected_objects=all_obs,
                                   active_object=frame_ob, object=frame_ob):
        bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, NAME + ".fbx"), use_selection=True, object_types={'MESH'},
                                 axis_forward='-Z', axis_up='Y', apply_scale_options='FBX_SCALE_ALL',
                                 add_leaf_bones=False, path_mode='COPY', embed_textures=True)

    # transparent shop render (rear three-quarter, so the belt and console screen show)
    sc.render.engine = 'BLENDER_EEVEE'
    sc.render.resolution_x = sc.render.resolution_y = 1024
    sc.render.film_transparent = True
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGBA'
    try: sc.view_settings.view_transform = 'Standard'
    except Exception: pass
    w = bpy.data.worlds.new("RenderWorld"); w.use_nodes = True; sc.world = w
    bgn = next(nn for nn in w.node_tree.nodes if nn.type == 'BACKGROUND')
    bgn.inputs[0].default_value = (0.8, 0.87, 1, 1); bgn.inputs[1].default_value = 0.6
    sun = bpy.data.lights.new("RenderSun", 'SUN'); sun.energy = 3; sun.angle = math.radians(10)
    so = bpy.data.objects.new("RenderSun", sun); so.rotation_euler = (math.radians(45), 0, math.radians(150))
    sc.collection.objects.link(so)
    cam = bpy.data.cameras.new("RenderCam"); cam.type = 'ORTHO'; cam.clip_end = 1000
    co = bpy.data.objects.new("RenderCam", cam); sc.collection.objects.link(co); sc.camera = co
    dv = Vector((1.1, 1.35, 1.0)).normalized()
    q = (-dv).to_track_quat('-Z', 'Y'); co.rotation_euler = q.to_euler()
    right = q @ Vector((1, 0, 0)); upv = q @ Vector((0, 1, 0))
    xs_ = [p.dot(right) for p in pts]; ys_ = [p.dot(upv) for p in pts]; zs_ = [p.dot(dv) for p in pts]
    cam.ortho_scale = max(max(xs_) - min(xs_), max(ys_) - min(ys_)) * 1.06
    co.location = right * (min(xs_) + max(xs_)) / 2 + upv * (min(ys_) + max(ys_)) / 2 + dv * (max(zs_) + 20)
    sc.frame_set(1)
    sc.render.filepath = os.path.join(OUT, "Render_Treadmill_" + THEME + ".png")
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(co); bpy.data.cameras.remove(cam)
    bpy.data.objects.remove(so); bpy.data.lights.remove(sun)
    sc.world = None; bpy.data.worlds.remove(w)

    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, NAME + ".blend"))
    print(THEME, 'saved', OUT)
