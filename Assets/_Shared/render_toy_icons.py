"""Render index icons for every toy .blend.

Run headless:
  blender -b -P Assets/_Shared/render_toy_icons.py -- [filter]

Output: Renders/Toys/<Rarity>/<ToyName>.png (512x512, transparent, 3/4 front view).
Optional filter = substring of the .blend path (e.g. "Kite") to render only matches.
"""
import bpy, os, sys, glob, math
from mathutils import Vector, Matrix

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ASSETS = os.path.join(ROOT, "Assets")
OUT = os.path.join(ROOT, "Renders", "Toys")
RES = 512
MARGIN = 1.12  # frame padding around the toy
VIEW_DIR = Vector((0.75, -1.0, 0.6)).normalized()  # camera sits front-right-above (toys face -Y)

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
flt = args[0].lower() if args else ""

files = sorted(glob.glob(os.path.join(ASSETS, "**", "SM_Toy_*.blend"), recursive=True))
files = [f for f in files if "_Tests" not in f and flt in f.lower()]  # filter matches the path (e.g. "newtoys")


def setup_scene():
    scene = bpy.context.scene
    for o in list(scene.objects):
        if o.type in {"CAMERA", "LIGHT"}:
            bpy.data.objects.remove(o, do_unlink=True)
    meshes = [o for o in scene.objects if o.type == "MESH" and o.visible_get()]
    if not meshes:
        return None

    # world bounds
    pts = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    center = (lo + hi) / 2

    # orthographic camera fitted to the projected bounds
    cam_data = bpy.data.cameras.new("IconCam")
    cam_data.type = "ORTHO"
    cam = bpy.data.objects.new("IconCam", cam_data)
    scene.collection.objects.link(cam)
    dist = (hi - lo).length * 3 + 10
    cam.location = center + VIEW_DIR * dist
    cam.rotation_euler = (-VIEW_DIR).to_track_quat("-Z", "Y").to_euler()
    bpy.context.view_layer.update()
    inv = cam.matrix_world.inverted()
    local = [inv @ p for p in pts]
    xs = [p.x for p in local]; ys = [p.y for p in local]
    w = max(xs) - min(xs); h = max(ys) - min(ys)
    # recentre on the projected box
    shift = cam.matrix_world.to_3x3() @ Vector(((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, 0))
    cam.location += shift
    cam_data.ortho_scale = max(w, h) * MARGIN
    cam_data.clip_end = dist * 3
    scene.camera = cam

    # lights: key sun, fill sun, soft world
    def sun(name, rot, energy):
        d = bpy.data.lights.new(name, "SUN")
        d.energy = energy
        d.angle = math.radians(10)
        o = bpy.data.objects.new(name, d)
        o.rotation_euler = [math.radians(a) for a in rot]
        scene.collection.objects.link(o)
    sun("Key", (50, 0, 30), 3.0)
    sun("Fill", (60, 0, -120), 1.0)
    sun("Rim", (-60, 0, 180), 1.5)

    world = scene.world or bpy.data.worlds.new("World")
    scene.world = world
    world.use_nodes = True
    bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value = (1, 1, 1, 1)
    bg.inputs[1].default_value = 0.6
    return scene


def setup_render(scene):
    r = scene.render
    for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        try:
            r.engine = eng
            break
        except TypeError:
            pass
    r.resolution_x = r.resolution_y = RES
    r.resolution_percentage = 100
    r.film_transparent = True
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGBA"
    try:
        scene.view_settings.view_transform = "Standard"
    except TypeError:
        pass
    scene.view_settings.look = "None"
    try:
        scene.eevee.taa_render_samples = 32
    except AttributeError:
        pass


done = 0
for f in files:
    bpy.ops.wm.open_mainfile(filepath=f)
    scene = setup_scene()
    if scene is None:
        print("SKIP (no mesh):", f)
        continue
    setup_render(scene)
    name = os.path.splitext(os.path.basename(f))[0]  # SM_Toy_<Rarity>_<Name>
    parts = name.split("_", 3)
    rarity, toy = parts[2], parts[3]
    out_dir = os.path.join(OUT, rarity)
    os.makedirs(out_dir, exist_ok=True)
    scene.render.filepath = os.path.join(out_dir, toy + ".png")
    bpy.ops.render.render(write_still=True)
    done += 1
    print("RENDERED", done, "/", len(files), scene.render.filepath)

print("DONE", done, "of", len(files))
