# Builds the 5 Special toys (Santa event) headless: runs each build_<toy>.py, then saves the .blend, exports the FBX,
# writes <NAME>_colors.json (part colours + which parts are Neon, used to colour them in Studio) and a render.
#   blender --background --factory-startup --python build_special_toys.py [-- ToyName]
# Output flat in Assets/Special/ (mass-import the whole folder).
import bpy, os, sys, json, math
from mathutils import Vector

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Special"
TOYS = ["ReindeerPlush", "GingerbreadHouse", "ToySanta", "MiniChristmasTree", "GoldenJingleBell"]
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if argv:
    TOYS = [t for t in TOYS if t in argv]


def render(path, objs):
    sc = bpy.context.scene
    for eng in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE', 'BLENDER_WORKBENCH'):
        try:
            sc.render.engine = eng
            break
        except TypeError:
            pass
    sc.render.resolution_x = sc.render.resolution_y = 512
    sc.render.film_transparent = True
    sc.view_settings.view_transform = 'Standard'
    w = bpy.data.worlds.new("W")
    w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
    bg.inputs[0].default_value = (0.75, 0.78, 0.85, 1)
    bg.inputs[1].default_value = 0.9
    sc.world = w
    sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", 'SUN'))
    sun.data.energy = 3.2
    sun.rotation_euler = (math.radians(50), math.radians(10), math.radians(-35))
    sc.collection.objects.link(sun)
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    cam.data.lens = 50
    sc.collection.objects.link(cam)
    sc.camera = cam
    zs = [v.co.z for o in objs for v in o.data.vertices]
    c = Vector((0, 0, (max(zs) + min(zs)) / 2))
    cam.location = c + Vector((-0.55, -1.0, 0.35)).normalized() * (max(zs) * 2.6 + 3)
    cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


for toy in TOYS:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    g = {"__name__": "__main__"}
    exec(open(os.path.join(DIR, "build_%s.py" % toy.lower()), encoding="utf-8-sig").read(), g)
    name = g["NAME"]
    col = bpy.data.collections[g["COLLECTION"]]
    objs = list(col.objects)
    with open(os.path.join(DIR, name + "_colors.json"), "w") as f:
        json.dump({"colors": g["COLORS"], "neon": list(g.get("NEON", ()))}, f, indent=1)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(DIR, name + ".blend"))
    with bpy.context.temp_override(selected_objects=objs, active_object=objs[0]):
        bpy.ops.export_scene.fbx(filepath=os.path.join(DIR, name + ".fbx"), use_selection=True,
                                 axis_forward='-Z', axis_up='Y', apply_scale_options='FBX_SCALE_ALL',
                                 object_types={'MESH'}, add_leaf_bones=False)
    render(os.path.join(DIR, "Render_" + name + ".png"), objs)
print("DONE")
