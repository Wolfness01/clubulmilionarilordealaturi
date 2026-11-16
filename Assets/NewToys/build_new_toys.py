# Builds the 100 new toys (roster 97-196) headless, flat into Assets/NewToys/ so they can be bulk-imported.
#   blender --background --factory-startup --python build_new_toys.py [-- ToyId ToyId ...]
# Toy definitions live in defs_<rarity>.py (one @toy function per toy, using the toy_lib.py helpers + the extras below).
# Per toy: SM_Toy_<Rarity>_<Id>.fbx / .blend, <name>_colors.json (part colours, Neon, Glass and Ice parts);
# preview render -> Renders/Toys_NewPreviews/<Rarity>/<Id>.png.
# Every toy is auto-scaled to its rarity's size (largest side), never wider than 3.5 studs or taller than 4.2.
import bpy, os, sys, json, math, traceback, time
from mathutils import Vector

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\NewToys"
LIB = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py"
RARITIES = ["Uncommon", "Rare", "Epic", "Legendary", "Mythic", "Godly", "Secret", "Divine", "Celestial", "Ancient"]
TARGET = {"Uncommon": 2.5, "Rare": 2.7, "Epic": 2.9, "Legendary": 3.1, "Mythic": 3.2, "Godly": 3.3,
          "Secret": 3.4, "Divine": 3.5, "Celestial": 3.6, "Ancient": 3.8}
MAX_XY, MAX_Z = 3.5, 4.2
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
NO_RENDER = "--norender" in argv
argv = [a for a in argv if not a.startswith("--")]

EXTRAS = r'''
import math as _m
def _orient(a, b):
    dx, dy, dz = b[0] - a[0], b[1] - a[1], b[2] - a[2]
    L = _m.sqrt(dx * dx + dy * dy + dz * dz)
    yaw = _m.degrees(_m.atan2(dy, dx))
    pitch = _m.degrees(_m.atan2(dz, _m.hypot(dx, dy)))
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2)
    return L, mid, (0, -pitch, yaw)

def bar(part, a, b, w=0.08, h=None, bev=0.0):
    """Square bar from point a to point b."""
    L, mid, rot = _orient(a, b)
    box(part, mid, (L, w, h or w), rot, bev=bev)

def rod(part, a, b, r=0.05, segs=8, r2=None):
    """Round rod (or cone with r2) from point a to point b."""
    L, mid, rot = _orient(a, b)
    cyl(part, mid, r, L, axis='X', rot=rot, segs=segs, r2=r2)

def path(part, pts, r=0.05, segs=8, joints=True):
    for i in range(len(pts) - 1):
        rod(part, pts[i], pts[i + 1], r, segs)
        if joints and 0 < i:
            blob(part, pts[i], (r, r, r), subdiv=1)

def sph(part, c, r, subdiv=2):
    blob(part, c, (r, r, r), subdiv=subdiv)

def arc(c, R, a0, a1, n, plane='XZ'):
    """Points on a circle arc (degrees). plane XZ = upright facing -Y, XY = flat, YZ = side."""
    out = []
    for i in range(n + 1):
        a = _m.radians(a0 + (a1 - a0) * i / n)
        u, v = R * _m.cos(a), R * _m.sin(a)
        if plane == 'XZ': out.append((c[0] + u, c[1], c[2] + v))
        elif plane == 'XY': out.append((c[0] + u, c[1] + v, c[2]))
        else: out.append((c[0], c[1] + u, c[2] + v))
    return out

def lathe(part, prof, c=(0, 0, 0), segs=16):
    """Surface of revolution around Z from a profile [(radius, z), ...] bottom to top, capped."""
    import bmesh as _bm
    from mathutils import Vector as _V
    t = _bm.new()
    rings = []
    for r, z in prof:
        ring = []
        for k in range(segs):
            a = 2 * _m.pi * k / segs
            ring.append(t.verts.new((c[0] + max(r, 0.001) * _m.cos(a), c[1] + max(r, 0.001) * _m.sin(a), c[2] + z)))
        rings.append(ring)
    for i in range(len(rings) - 1):
        for k in range(segs):
            t.faces.new((rings[i][k], rings[i][(k + 1) % segs], rings[i + 1][(k + 1) % segs], rings[i + 1][k]))
    t.faces.new(list(reversed(rings[0])))
    t.faces.new(rings[-1])
    _merge(part, t)

def star(part, c, R, r, depth, n=5, rot=(0, 0, 0)):
    """Flat star facing -Y (points in the XZ plane), thickness along Y."""
    pts = []
    for i in range(2 * n):
        a = _m.pi / 2 + _m.pi * i / n
        rr = R if i % 2 == 0 else r
        pts.append((rr * _m.cos(a), rr * _m.sin(a)))
    prism(part, pts, -depth / 2, depth / 2, c=c, rot=(rot[0], rot[1], rot[2] + 90))

def wheel(part, hub, c, r, w, axis='X', segs=14):
    cyl(part, c, r, w, axis=axis, segs=segs)
    off = w / 2 + 0.01
    if axis == 'X':
        for s in (1, -1): cyl(hub, (c[0] + s * off, c[1], c[2]), r * 0.5, 0.04, axis='X', segs=10)
    else:
        for s in (1, -1): cyl(hub, (c[0], c[1] + s * off, c[2]), r * 0.5, 0.04, axis='Y', segs=10)

def eyes(white, pupil, c, gap, r=0.14, fwd=-1):
    for s in (1, -1):
        sph(white, (c[0] + s * gap, c[1], c[2]), r)
        sph(pupil, (c[0] + s * gap, c[1] + fwd * r * 0.7, c[2]), r * 0.55)
'''

REG = []


def toy(tid, name, rarity, colors, neon=(), glass=(), smooth=(), ice=()):
    def deco(fn):
        REG.append(dict(id=tid, name=name, rarity=rarity, colors=colors, neon=list(neon), glass=list(glass), ice=list(ice),
                        smooth=tuple(smooth), fn=fn.__name__))
        return fn
    return deco


def load_defs():
    for r in RARITIES:
        p = os.path.join(DIR, "defs_%s.py" % r.lower())
        if os.path.exists(p):
            ns = {"toy": toy}
            exec(open(p, encoding="utf-8").read(), ns)


def render(path, objs):
    sc = bpy.context.scene
    for eng in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE', 'BLENDER_WORKBENCH'):
        try:
            sc.render.engine = eng
            break
        except TypeError:
            pass
    sc.render.resolution_x = sc.render.resolution_y = 384
    sc.render.film_transparent = True
    sc.view_settings.view_transform = 'Standard'
    w = bpy.data.worlds.new("W"); w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
    bg.inputs[0].default_value = (0.75, 0.78, 0.85, 1); bg.inputs[1].default_value = 0.9
    sc.world = w
    sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", 'SUN'))
    sun.data.energy = 3.2
    sun.rotation_euler = (math.radians(50), math.radians(10), math.radians(-35))
    sc.collection.objects.link(sun)
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    cam.data.type = 'ORTHO'
    sc.collection.objects.link(cam); sc.camera = cam
    vs = [o.matrix_world @ v.co for o in objs for v in o.data.vertices]
    lo = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
    hi = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
    c = (lo + hi) / 2
    cam.data.ortho_scale = max((hi - lo).length * 1.08, 0.5)
    cam.location = c + Vector((-0.55, -1.0, 0.45)).normalized() * 20
    cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


load_defs()
todo = [t for t in REG if not argv or t["id"] in argv]
report = {}
rp = os.path.join(DIR, "build_report.json")
if os.path.exists(rp):
    try: report = json.load(open(rp))
    except Exception: report = {}
src_lib = open(LIB, encoding="utf-8").read()
for t in todo:
    t0 = time.time()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    name = "SM_Toy_%s_%s" % (t["rarity"], t["id"])
    g = {"__name__": "__main__", "NAME": name, "COLLECTION": "Toy_" + t["id"], "COLORS": t["colors"],
         "SMOOTH": t["smooth"], "toy": toy}
    try:
        exec(src_lib, g)
        exec(EXTRAS, g)
        g["new_parts"]()
        exec(open(os.path.join(DIR, "defs_%s.py" % t["rarity"].lower()), encoding="utf-8").read(), g)
        g[t["fn"]]()
        # auto-scale to the rarity size
        vs = [v.co for bm in g["parts"].values() for v in bm.verts]
        sx = max(v.x for v in vs) - min(v.x for v in vs)
        sy = max(v.y for v in vs) - min(v.y for v in vs)
        sz = max(v.z for v in vs) - min(v.z for v in vs)
        s = min(TARGET[t["rarity"]] / max(sx, sy, sz), MAX_XY / max(sx, sy), MAX_Z / sz)
        # centre the footprint on the origin
        cx = (max(v.x for v in vs) + min(v.x for v in vs)) / 2
        cy = (max(v.y for v in vs) + min(v.y for v in vs)) / 2
        for bm in g["parts"].values():
            for v in bm.verts:
                v.co.x -= cx; v.co.y -= cy
        g["SCALE"] = s
        g["finalize"]()
        col = bpy.data.collections[g["COLLECTION"]]
        objs = list(col.objects)
        tris = sum(len(p.vertices) - 2 for o in objs for p in o.data.polygons)
        used = [o.name for o in objs]
        with open(os.path.join(DIR, name + "_colors.json"), "w") as f:
            json.dump({"id": t["id"], "name": t["name"], "rarity": t["rarity"],
                       "colors": {k: v for k, v in t["colors"].items() if k in used},
                       "neon": [n for n in t["neon"] if n in used], "glass": [n for n in t["glass"] if n in used], "ice": [n for n in t["ice"] if n in used]}, f, indent=1)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(DIR, name + ".blend"))
        with bpy.context.temp_override(selected_objects=objs, active_object=objs[0]):
            bpy.ops.export_scene.fbx(filepath=os.path.join(DIR, name + ".fbx"), use_selection=True,
                                     axis_forward='-Z', axis_up='Y', apply_scale_options='FBX_SCALE_ALL',
                                     object_types={'MESH'}, add_leaf_bones=False)
        if not NO_RENDER:
            rdir = os.path.join(os.path.dirname(os.path.dirname(DIR)), "Renders", "Toys_NewPreviews", t["rarity"])
            os.makedirs(rdir, exist_ok=True)
            render(os.path.join(rdir, t["id"] + ".png"), objs)
        vs = [v.co for o in objs for v in o.data.vertices]
        size = [round(max(v[i] for v in vs) - min(v[i] for v in vs), 2) for i in range(3)]
        report[t["id"]] = {"name": name, "tris": tris, "size": size, "parts": len(objs), "ok": True}
        print("OK", name, tris, size, round(time.time() - t0, 1), "s")
    except Exception as e:
        report[t["id"]] = {"name": name, "ok": False, "error": traceback.format_exc()}
        print("FAIL", name, traceback.format_exc())
json.dump(report, open(rp, "w"), indent=1)
print("DONE", sum(1 for t in todo if report.get(t["id"], {}).get("ok")), "/", len(todo))
