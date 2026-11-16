# Packs the built toys of each rarity into one FBX (Assets/NewToys/_Combined/SM_NewToys_<Rarity>.fbx) for a single upload.
# Every mesh is renamed <ToyId>__<Part>; toy i sits at x = i * GAP (origin = its bottom centre), so Studio can split them again.
#   blender --background --factory-startup --python combine_rarities.py
import bpy, os, re, json

DIR = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\NewToys"
OUT = os.path.join(DIR, "_Combined")
os.makedirs(OUT, exist_ok=True)
RARITIES = ["Uncommon", "Rare", "Epic", "Legendary", "Mythic", "Godly", "Secret", "Divine", "Celestial", "Ancient"]
GAP = 8.0
layout = {}
for r in RARITIES:
    ids = re.findall(r'@toy\("(\w+)"', open(os.path.join(DIR, "defs_%s.py" % r.lower()), encoding="utf-8").read())
    bpy.ops.wm.read_factory_settings(use_empty=True)
    col = bpy.data.collections.new("NewToys_" + r)
    bpy.context.scene.collection.children.link(col)
    layout[r] = []
    for i, tid in enumerate(ids):
        path = os.path.join(DIR, "SM_Toy_%s_%s.blend" % (r, tid))
        with bpy.data.libraries.load(path) as (src, dst):
            dst.objects = list(src.objects)
        for o in dst.objects:
            if o is None or o.type != 'MESH':
                continue
            part = o.name.split('.')[0]
            o.name = "%s__%s" % (tid, part)
            o.location.x += i * GAP
            col.objects.link(o)
        layout[r].append({"id": tid, "x": i * GAP})
    objs = list(col.objects)
    with bpy.context.temp_override(selected_objects=objs, active_object=objs[0]):
        bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, "SM_NewToys_%s.fbx" % r), use_selection=True,
                                 axis_forward='-Z', axis_up='Y', apply_scale_options='FBX_SCALE_ALL',
                                 object_types={'MESH'}, add_leaf_bones=False)
    print("COMBINED", r, len(ids), "toys", len(objs), "meshes")
json.dump(layout, open(os.path.join(OUT, "layout.json"), "w"), indent=1)
