# Builds one present per rarity from the base present (SM_Present_Wrap + SM_Present_Ribbon in
# Assets/Presents/SM_Present_Base.blend). Run in Blender with RARITY set, e.g.
#   RARITY = "Rare"; exec(open(r"...\build_presents.py").read())
# or RARITY = None to build all 10 (reopens the base file for each, so every .blend holds one asset).
# Output (flat, so all presents mass-import at once): Assets/Presents/SM_Present_<Rarity>.fbx/.blend + T_Present_<Rarity>.png
# Wrap = textured (rarity look from the reference picture), Ribbon = plain colour set in Studio (RIBBON_COLORS).
# Sizes grow with rarity: footprint 2.1 (Uncommon) -> 3.4 studs (Ancient), always fits the 3.8 pod pad.
import bpy, bmesh, math, os, random, colorsys

ROOT = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Presents"
BASE_BLEND = os.path.join(ROOT, "SM_Present_Base.blend")
TEX = 256

ORDER = ["Uncommon", "Rare", "Epic", "Legendary", "Mythic", "Godly", "Secret", "Divine", "Celestial", "Ancient"]
SCALE_MIN, SCALE_MAX = 0.80, 1.29

# gradient wraps: top colour -> bottom colour (sRGB 0-255), from the reference swatches
GRADIENTS = {
    "Uncommon": ((205, 205, 205), (105, 105, 105)),
    "Rare": ((70, 225, 255), (0, 70, 215)),
    "Epic": ((180, 110, 255), (85, 20, 165)),
    "Legendary": ((240, 220, 110), (125, 95, 10)),
    "Mythic": ((235, 105, 105), (105, 8, 8)),
    "Godly": ((245, 160, 75), (140, 80, 10)),
    "Secret": ((250, 250, 250), (8, 8, 8)),
}
# ribbon colours for Studio (the importer drops untextured colours)
RIBBON_COLORS = {
    "Uncommon": (255, 205, 60), "Rare": (255, 255, 255), "Epic": (255, 205, 60), "Legendary": (200, 30, 40),
    "Mythic": (255, 205, 60), "Godly": (255, 255, 255), "Secret": (200, 30, 40), "Divine": (255, 255, 255),
    "Celestial": (255, 255, 255), "Ancient": (255, 255, 255),
}


def lin(c):
    s = c / 255.0
    return ((s + 0.055) / 1.055) ** 2.4 if s > 0.04045 else s / 12.92


def make_pixels(rarity):
    """Returns a flat RGBA list (linear) for a TEX x TEX image; row 0 = bottom (v = 0)."""
    px = [0.0] * (TEX * TEX * 4)
    rnd = random.Random(7)

    def put(x, y, rgb):
        i = (y * TEX + x) * 4
        px[i], px[i + 1], px[i + 2], px[i + 3] = lin(rgb[0]), lin(rgb[1]), lin(rgb[2]), 1.0

    if rarity in GRADIENTS:
        top, bot = GRADIENTS[rarity]
        for y in range(TEX):
            t = y / (TEX - 1)
            rgb = tuple(bot[k] + (top[k] - bot[k]) * t for k in range(3))
            for x in range(TEX):
                put(x, y, rgb)
    elif rarity == "Divine":  # soft pastel holographic blur (pink / lilac / cyan / mint / butter)
        stops = [(255, 175, 220), (200, 170, 255), (165, 225, 255), (175, 250, 205), (255, 240, 170), (255, 175, 220)]
        for y in range(TEX):
            for x in range(TEX):
                u, v = x / TEX, y / TEX
                t = (0.5 + 0.25 * math.sin(2 * math.pi * (u * 1.1 + 0.35 * math.sin(2 * math.pi * v)))
                     + 0.25 * math.sin(2 * math.pi * (v * 0.9 + 0.3 * math.cos(2 * math.pi * u * 1.3)))) % 1.0
                seg = t * (len(stops) - 1)
                i0 = int(seg)
                f = seg - i0
                f = f * f * (3 - 2 * f)  # smooth blend
                c0, c1 = stops[i0], stops[min(i0 + 1, len(stops) - 1)]
                put(x, y, [c0[k] + (c1[k] - c0[k]) * f for k in range(3)])
    elif rarity == "Celestial":  # holographic swirl bands with dark outlines
        stops = [(255, 120, 220), (110, 230, 255), (150, 110, 255), (235, 240, 255), (255, 120, 220)]
        for y in range(TEX):
            for x in range(TEX):
                u, v = x / TEX, y / TEX
                t = (v * 2.2 + 0.28 * math.sin(2 * math.pi * (u * 1.6 + 0.4 * math.sin(2 * math.pi * v * 1.2)))) % 1.0
                seg = t * (len(stops) - 1)
                i0 = int(seg)
                f = seg - i0
                c0, c1 = stops[i0], stops[min(i0 + 1, len(stops) - 1)]
                rgb = [c0[k] + (c1[k] - c0[k]) * f for k in range(3)]
                edge = abs((t * 8) % 1.0 - 0.5)
                if edge > 0.46:  # thin dark outline between bands
                    rgb = [c * 0.35 for c in rgb]
                put(x, y, rgb)
    elif rarity == "Ancient":  # black sky with stars
        for y in range(TEX):
            for x in range(TEX):
                put(x, y, (8, 8, 16))
        for _ in range(160):  # small dots
            x, y = rnd.randrange(TEX), rnd.randrange(TEX)
            b = rnd.randint(150, 255)
            put(x, y, (b, b, b))
        for _ in range(14):  # 4-point sparkles
            cx, cy = rnd.randrange(6, TEX - 6), rnd.randrange(6, TEX - 6)
            arm = rnd.randint(3, 6)
            for d in range(-arm, arm + 1):
                b = 255 - abs(d) * (150 // arm)
                put(cx + d, cy, (b, b, b))
                put(cx, cy + d, (b, b, b))
    return px


def box_uvs(obj, flat_caps=False):
    """Each face shows the whole texture once (like the reference tiles): sides use (horizontal, height),
    top/bottom use (x, y). Gradients run top-to-bottom on every side; with flat_caps (gradient wraps)
    upward faces take the top colour and downward faces the bottom colour, so lids aren't half dark."""
    me = obj.data
    if not me.uv_layers:
        me.uv_layers.new(name="UVMap")
    bm = bmesh.new()
    bm.from_mesh(me)
    uv = bm.loops.layers.uv.active
    xs = [v.co.x for v in bm.verts]; ys = [v.co.y for v in bm.verts]; zs = [v.co.z for v in bm.verts]
    x0, x1, y0, y1, z0, z1 = min(xs), max(xs), min(ys), max(ys), min(zs), max(zs)
    w, d, h = max(x1 - x0, 1e-6), max(y1 - y0, 1e-6), max(z1 - z0, 1e-6)
    for f in bm.faces:
        n = f.normal
        ax = max((abs(n.x), "x"), (abs(n.y), "y"), (abs(n.z), "z"))[1]
        for l in f.loops:
            c = l.vert.co
            if ax == "z" and flat_caps:
                l[uv].uv = ((c.x - x0) / w, 0.97 if n.z > 0 else 0.03)
            elif ax == "z":
                l[uv].uv = ((c.x - x0) / w, (c.y - y0) / d)
            elif ax == "x":
                l[uv].uv = ((c.y - y0) / d, (c.z - z0) / h)
            else:
                l[uv].uv = ((c.x - x0) / w, (c.z - z0) / h)
    bm.to_mesh(me)
    bm.free()


def build(rarity):
    bpy.ops.wm.open_mainfile(filepath=BASE_BLEND)
    idx = ORDER.index(rarity)
    scale = SCALE_MIN + (SCALE_MAX - SCALE_MIN) * idx / (len(ORDER) - 1)
    folder = ROOT
    os.makedirs(folder, exist_ok=True)
    name = "SM_Present_" + rarity

    wrap_src = bpy.data.objects["SM_Present_Wrap"]
    rib_src = bpy.data.objects["SM_Present_Ribbon"]
    keep = {wrap_src.name, rib_src.name}
    for o in list(bpy.data.objects):  # this .blend holds only this asset
        if o.name not in keep:
            bpy.data.objects.remove(o, do_unlink=True)
    col = bpy.data.collections.new("Present_" + rarity)
    bpy.context.scene.collection.children.link(col)
    for o in (wrap_src, rib_src):
        for c in list(o.users_collection):
            c.objects.unlink(o)
        col.objects.link(o)
        o.data = o.data.copy()
        o.scale = (scale, scale, scale)
        o.location = (0, 0, 0)
    for c in list(bpy.data.collections):
        if c is not col and not c.objects:
            bpy.data.collections.remove(c)
    bpy.ops.object.select_all(action='DESELECT')
    for o in (wrap_src, rib_src):
        o.select_set(True)
    bpy.context.view_layer.objects.active = wrap_src
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    wrap_src.name = name + "_Wrap"
    rib_src.name = name + "_Ribbon"

    # wrap texture
    img_name = "T_Present_" + rarity
    img = bpy.data.images.new(img_name, TEX, TEX, alpha=False)
    img.pixels = make_pixels(rarity)
    img.filepath_raw = os.path.join(folder, img_name + ".png")
    img.file_format = 'PNG'
    img.save()
    box_uvs(wrap_src, flat_caps=rarity in GRADIENTS)
    mat = bpy.data.materials.new("M_Present_" + rarity + "_Wrap")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = img
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.4
    wrap_src.data.materials.clear()
    wrap_src.data.materials.append(mat)

    # ribbon plain colour (set the same colour on the MeshPart in Studio)
    rmat = bpy.data.materials.new("M_Present_" + rarity + "_Ribbon")
    rmat.use_nodes = True
    rb = next(n for n in rmat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    rgb = [lin(c) for c in RIBBON_COLORS[rarity]]
    rb.inputs["Base Color"].default_value = (*rgb, 1.0)
    rmat.diffuse_color = (*rgb, 1.0)
    rib_src.data.materials.clear()
    rib_src.data.materials.append(rmat)

    tris = sum(len(p.vertices) - 2 for o in (wrap_src, rib_src) for p in o.data.polygons)
    dims = [max(o.dimensions[k] for o in (wrap_src, rib_src)) for k in range(3)]

    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(folder, name + ".blend"))
    bpy.ops.object.select_all(action='DESELECT')
    for o in (wrap_src, rib_src):
        o.select_set(True)
    win = bpy.context.window_manager.windows[0]
    # after open_mainfile inside a script the context is stale: pass window + selection explicitly
    with bpy.context.temp_override(window=win, selected_objects=[wrap_src, rib_src], active_object=wrap_src):
        bpy.ops.export_scene.fbx(filepath=os.path.join(folder, name + ".fbx"), use_selection=True,
                                 axis_forward='-Z', axis_up='Y', apply_scale_options='FBX_SCALE_ALL',
                                 object_types={'MESH'}, add_leaf_bones=False, path_mode='COPY', embed_textures=True)
    print(rarity, "scale", round(scale, 3), "size", [round(v, 2) for v in dims], "tris", tris)


if globals().get("RARITY"):
    build(RARITY)
else:
    for r in ORDER:
        build(r)
