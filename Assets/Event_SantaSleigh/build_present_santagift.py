# Event present dropped by the flying Santa ("Santa's Gift"), built from the same base present as the
# 10 rarity presents (SM_Present_Base.blend) so it matches them, but bigger and dressed up:
# crimson wrap with gold snowflakes + gold frame on every face, gold ribbon with gold corner guards,
# and a glowing star on top of the bow + 4 gems on the lid corners (_Glow mesh -> Neon in Studio).
# Headless:  blender --background --factory-startup --python build_present_santagift.py
# Output (Assets/Event_SantaSleigh, next to the sleigh; the base mesh is read from Assets/Presents):
#   SM_Present_SantaGift.fbx/.blend, T_Present_SantaGift.png, Render_Present_SantaGift.png
# Studio: Ribbon Color (255,205,60) SmoothPlastic; Glow Neon (255,196,40).
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix

ROOT = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Presents"
BASE_BLEND = os.path.join(ROOT, "SM_Present_Base.blend")
OUT = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Event_SantaSleigh"
NAME = "SM_Present_SantaGift"
SCALE = 1.38          # Ancient is 1.29 -> 3.58 stud footprint, still fits the 3.8 pod pad
TEX = 256


def lin(c):
    s = c / 255.0
    return ((s + 0.055) / 1.055) ** 2.4 if s > 0.04045 else s / 12.92


def make_pixels():
    img = [[(0, 0, 0)] * TEX for _ in range(TEX)]
    top, bot = (215, 25, 45), (105, 4, 22)
    for y in range(TEX):
        t = y / (TEX - 1)
        c = tuple(bot[k] + (top[k] - bot[k]) * t for k in range(3))
        for x in range(TEX):
            img[y][x] = c
    gold, pale = (255, 200, 60), (255, 236, 160)

    def put(x, y, c):
        if 0 <= x < TEX and 0 <= y < TEX:
            img[y][x] = c

    def disc(cx, cy, r, c):
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if dx * dx + dy * dy <= r * r:
                    put(cx + dx, cy + dy, c)

    def line(x0, y0, x1, y1, w, c):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for i in range(n + 1):
            t = i / n
            disc(int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t)), w, c)

    def flake(cx, cy, r, c):
        for k in range(6):
            a = math.radians(90 + k * 60)
            ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
            line(cx, cy, ex, ey, 1, c)
            for f in (0.5, 0.75):  # side twigs
                bx, by = cx + r * f * math.cos(a), cy + r * f * math.sin(a)
                for s in (-1, 1):
                    b = a + s * math.radians(45)
                    line(bx, by, bx + r * 0.28 * math.cos(b), by + r * 0.28 * math.sin(b), 0, c)
        disc(int(cx), int(cy), max(2, r // 6), c)

    rnd = random.Random(12)
    # big + small snowflakes (kept away from the centre cross, where the ribbon covers the wrap)
    for cx, cy, r in ((64, 64, 30), (192, 192, 30), (192, 64, 22), (64, 192, 22)):
        flake(cx, cy, r, gold)
    for _ in range(26):
        x, y = rnd.randrange(14, TEX - 14), rnd.randrange(14, TEX - 14)
        if abs(x - 128) < 30 or abs(y - 128) < 30:
            continue
        flake(x, y, rnd.choice((6, 8, 9)), pale)
    for _ in range(70):  # glitter
        x, y = rnd.randrange(TEX), rnd.randrange(TEX)
        put(x, y, pale)
    # gold frame on every face
    for y in range(TEX):
        for x in range(TEX):
            e = min(x, y, TEX - 1 - x, TEX - 1 - y)
            if e < 9:
                img[y][x] = gold if e > 1 else (150, 95, 10)
            elif e < 11:
                img[y][x] = (120, 70, 5)
    px = []
    for row in img:
        for c in row:
            px += [lin(c[0]), lin(c[1]), lin(c[2]), 1.0]
    return px


def box_uvs(obj):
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
            if ax == "z":
                l[uv].uv = ((c.x - x0) / w, (c.y - y0) / d)
            elif ax == "x":
                l[uv].uv = ((c.y - y0) / d, (c.z - z0) / h)
            else:
                l[uv].uv = ((c.x - x0) / w, (c.z - z0) / h)
    bm.to_mesh(me)
    bm.free()


def add_box(bm, c, s, rot_z=0.0, bev=0.03):
    tmp = bmesh.new()
    bmesh.ops.create_cube(tmp, size=1.0)
    bmesh.ops.scale(tmp, vec=Vector(s), verts=tmp.verts)
    if bev:
        bmesh.ops.bevel(tmp, geom=list(tmp.verts) + list(tmp.edges), offset=bev, segments=1, affect='EDGES', profile=0.5)
    bmesh.ops.transform(tmp, matrix=Matrix.Translation(Vector(c)) @ Matrix.Rotation(rot_z, 4, 'Z'), verts=tmp.verts)
    _merge(bm, tmp)


def _merge(bm, tmp):
    vm = {v: bm.verts.new(v.co) for v in tmp.verts}
    for f in tmp.faces:
        bm.faces.new([vm[v] for v in f.verts])
    tmp.free()


def add_star(bm, c, r_out, r_in, depth, rot_x=0.0):
    """5-point star standing up (faces -Y / +Y), centre c."""
    tmp = bmesh.new()
    front, back = [], []
    for i in range(10):
        a = math.radians(90 + i * 36)
        r = r_out if i % 2 == 0 else r_in
        x, z = r * math.cos(a), r * math.sin(a)
        front.append(tmp.verts.new((x, -depth / 2, z)))
        back.append(tmp.verts.new((x, depth / 2, z)))
    cf, cb = tmp.verts.new((0, -depth * 0.9, 0)), tmp.verts.new((0, depth * 0.9, 0))  # puffed centre
    for i in range(10):
        j = (i + 1) % 10
        tmp.faces.new((cf, front[j], front[i]))
        tmp.faces.new((cb, back[i], back[j]))
        tmp.faces.new((front[i], front[j], back[j], back[i]))
    bmesh.ops.recalc_face_normals(tmp, faces=tmp.faces)
    bmesh.ops.transform(tmp, matrix=Matrix.Translation(Vector(c)) @ Matrix.Rotation(rot_x, 4, 'X'), verts=tmp.verts)
    _merge(bm, tmp)


def add_gem(bm, c, r):
    tmp = bmesh.new()
    bmesh.ops.create_icosphere(tmp, subdivisions=0, radius=1.0)  # 20 tris, faceted gem
    bmesh.ops.scale(tmp, vec=(r, r, r * 1.3), verts=tmp.verts)
    bmesh.ops.translate(tmp, vec=Vector(c), verts=tmp.verts)
    _merge(bm, tmp)


def material(name, rgb, img=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    if img:
        t = m.node_tree.nodes.new("ShaderNodeTexImage")
        t.image = img
        m.node_tree.links.new(t.outputs["Color"], b.inputs["Base Color"])
    else:
        col = (*[lin(v) for v in rgb], 1.0)
        b.inputs["Base Color"].default_value = col
        m.diffuse_color = col
    b.inputs["Roughness"].default_value = 0.35
    return m, b


def build():
    bpy.ops.wm.open_mainfile(filepath=BASE_BLEND)
    wrap = bpy.data.objects["SM_Present_Wrap"]
    rib = bpy.data.objects["SM_Present_Ribbon"]
    for o in list(bpy.data.objects):
        if o not in (wrap, rib):
            bpy.data.objects.remove(o, do_unlink=True)
    col = bpy.data.collections.new("Present_SantaGift")
    bpy.context.scene.collection.children.link(col)
    for o in (wrap, rib):
        for c in list(o.users_collection):
            c.objects.unlink(o)
        col.objects.link(o)
        o.data = o.data.copy()
        o.scale = (SCALE, SCALE, SCALE)
        o.location = (0, 0, 0)
    for c in list(bpy.data.collections):
        if c is not col and not c.objects:
            bpy.data.collections.remove(c)
    bpy.ops.object.select_all(action='DESELECT')
    for o in (wrap, rib):
        o.select_set(True)
    bpy.context.view_layer.objects.active = wrap
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    wrap.name, rib.name = NAME + "_Wrap", NAME + "_Ribbon"

    wz = [v.co.z for v in wrap.data.vertices]
    wx = [v.co.x for v in wrap.data.vertices]
    lid_top, half = max(wz), max(wx)
    bow_top = max(v.co.z for v in rib.data.vertices)
    zs = sorted(set(round(z, 3) for z in wz))
    lid_bottom = max(z for z in zs if z < lid_top - 0.3)  # where the lid overhang starts
    print("lid_top", lid_top, "lid_bottom", lid_bottom, "half", half, "bow_top", bow_top)

    # gold corner guards on the lid + base corners -> ribbon mesh (gold)
    bm = bmesh.new()
    bm.from_mesh(rib.data)
    g = 0.42
    for sx in (1, -1):
        for sy in (1, -1):
            add_box(bm, (sx * (half - g / 2 + 0.03), sy * (half - g / 2 + 0.03), lid_top - 0.12), (g, g, 0.3), bev=0)
            add_box(bm, (sx * (half - 0.12), sy * (half - 0.12), 0.32), (0.34, 0.34, 0.66), bev=0)
    # star stem
    add_box(bm, (0, 0, bow_top + 0.12), (0.22, 0.22, 0.4), bev=0.03)
    bm.to_mesh(rib.data)
    bm.free()

    # glow: star + gems
    gm = bpy.data.meshes.new(NAME + "_Glow")
    bm = bmesh.new()
    star_c = bow_top + 0.85
    add_star(bm, (0, 0, star_c), 0.72, 0.31, 0.26)
    for sx in (1, -1):
        for sy in (1, -1):
            add_gem(bm, (sx * (half - 0.2), sy * (half - 0.2), lid_top + 0.12), 0.16)
    bm.to_mesh(gm)
    bm.free()
    glow = bpy.data.objects.new(NAME + "_Glow", gm)
    col.objects.link(glow)

    # materials
    img = bpy.data.images.new("T_Present_SantaGift", TEX, TEX, alpha=False)
    img.pixels = make_pixels()
    img.filepath_raw = os.path.join(OUT, "T_Present_SantaGift.png")
    img.file_format = 'PNG'
    img.save()
    box_uvs(wrap)
    mw, _ = material("M_Present_SantaGift_Wrap", None, img)
    mr, br = material("M_Present_SantaGift_Ribbon", (255, 205, 60))
    br.inputs["Metallic"].default_value = 0.6
    mg, bg = material("M_Present_SantaGift_Glow", (255, 196, 40))
    bg.inputs["Emission Color"].default_value = (*[lin(v) for v in (255, 220, 120)], 1)
    bg.inputs["Emission Strength"].default_value = 0.5
    for o, m in ((wrap, mw), (rib, mr), (glow, mg)):
        o.data.materials.clear()
        o.data.materials.append(m)

    objs = (wrap, rib, glow)
    tris = {o.name: sum(len(p.vertices) - 2 for p in o.data.polygons) for o in objs}
    print("TRIS", tris, "total", sum(tris.values()))
    zmax = max(v.co.z for o in objs for v in o.data.vertices)
    print("SIZE footprint", round(2 * half, 2), "height", round(zmax, 2))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, NAME + ".blend"))
    win = bpy.context.window_manager.windows[0] if bpy.context.window_manager.windows else None
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    kw = dict(selected_objects=list(objs), active_object=wrap)
    if win:
        kw["window"] = win
    with bpy.context.temp_override(**kw):
        bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, NAME + ".fbx"), use_selection=True,
                                 axis_forward='-Z', axis_up='Y', apply_scale_options='FBX_SCALE_ALL',
                                 object_types={'MESH'}, add_leaf_bones=False, path_mode='COPY', embed_textures=True)
    return zmax


def render(zmax):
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
    bgn = next(nd for nd in world.node_tree.nodes if nd.type == 'BACKGROUND')
    bgn.inputs[0].default_value = (0.7, 0.75, 0.85, 1)
    bgn.inputs[1].default_value = 0.8
    sc.world = world
    sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", 'SUN'))
    sun.data.energy = 3.5
    sun.rotation_euler = (math.radians(50), math.radians(10), math.radians(-35))
    sc.collection.objects.link(sun)
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    c = Vector((0, 0, zmax * 0.5))
    cam.data.lens = 50
    cam.location = c + Vector((-0.75, -1.0, 0.6)).normalized() * 13.5
    cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(OUT, "Render_Present_SantaGift.png")
    bpy.ops.render.render(write_still=True)


render(build())
print("DONE")
