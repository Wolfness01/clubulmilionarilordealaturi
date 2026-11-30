"""Steal a Present! thumbnail scenes, built on the CTR Pack's Blender template with the game's own models.
Run:  blender -b --factory-startup --disable-autoexec "<CTR Template (4.5+).blend>" --python steal_scene.py -- <scene> <out.png> <faces dir> [percent] [samples]
Renders the subjects on a snow baseplate with a transparent sky; <out>.json gets screen points (1920x1080) for the comp."""
import bpy, bmesh, sys, math, os, json, random
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view

ARGS = sys.argv[sys.argv.index("--") + 1:]
SCENE, OUT, FACES = ARGS[0], ARGS[1], ARGS[2]
PCT = int(ARGS[3]) if len(ARGS) > 3 else 100
SAMPLES = int(ARGS[4]) if len(ARGS) > 4 else 128
REPO = r"D:\rbx\clubulmilionarilordealaturi"
ENEMY = REPO + r"\Assets\Enemy"
sc = bpy.context.scene
col = bpy.data.collections.new("Built")
sc.collection.children.link(col)
MARKS = {}
random.seed(11)


def upd():
    bpy.context.view_layer.update()


# ---------------------------------------------------------------- rig helpers (from the pack's ctr_scene.py)
def fk_only(arm):
    if arm.animation_data:
        for d in list(arm.animation_data.drivers):
            if "constraints" in d.data_path:
                arm.animation_data.drivers.remove(d)
    for pb in arm.pose.bones:
        for c in pb.constraints:
            if c.type in ("IK", "COPY_ROTATION", "LIMIT_ROTATION"):
                c.influence = 0.0
                c.mute = True


def family(arm):
    out = [arm]
    for o in bpy.data.objects:
        p = o.parent
        while p:
            if p == arm:
                out.append(o)
                break
            p = p.parent
    return out


def clone(arm, name):
    m = {}
    for o in family(arm):
        c = o.copy()
        if o.type == "ARMATURE":
            c.data = o.data.copy()
        for cl in o.users_collection:
            cl.objects.link(c)
        m[o] = c
    for o, c in m.items():
        if o.parent in m:
            c.parent = m[o.parent]
        if c.type == "ARMATURE":
            for pb in c.pose.bones:
                for k in pb.constraints:
                    if getattr(k, "target", None) == arm:
                        k.target = c
        for md in c.modifiers:
            if md.type == "ARMATURE" and md.object == arm:
                md.object = m[arm]
    m[arm].name = name
    return m[arm]


def place(arm, loc, yaw):
    """Template rigs: yaw 0 faces -Y (the camera)."""
    arm.location = Vector(loc)
    arm.rotation_euler = (0, 0, math.radians(yaw) + math.pi)
    upd()


def turn(arm, bone, axis, deg):
    upd()
    pb = arm.pose.bones[bone]
    inv = arm.matrix_world.inverted()
    ax = (inv.to_3x3() @ Vector(axis)).normalized()
    head = pb.matrix.translation.copy()
    pb.matrix = Matrix.Translation(head) @ Matrix.Rotation(math.radians(deg), 4, ax) @ Matrix.Translation(-head) @ pb.matrix
    upd()


def aim(arm, bone, target):
    upd()
    pb = arm.pose.bones[bone]
    mw = arm.matrix_world
    head, tail = mw @ pb.head, mw @ pb.tail
    cur, want = (tail - head).normalized(), (Vector(target) - head).normalized()
    q = cur.rotation_difference(want)
    wq = mw.to_quaternion()
    qa = wq.inverted() @ q @ wq
    h = pb.matrix.translation.copy()
    pb.matrix = Matrix.Translation(h) @ qa.to_matrix().to_4x4() @ Matrix.Translation(-h) @ pb.matrix
    upd()


def reach(arm, side, wrist, hint, hand=None, up="Upperarm.", lo="Lowerarm.", hb="Hand."):
    upd()
    if up == "UpperArm":  # enemy rigs: RightUpperArm / RightLowerArm / RightHand
        up, lo, hb = side + "UpperArm", side + "LowerArm", side + "Hand"
        side = ""
    mw = arm.matrix_world
    ub, lb = arm.pose.bones[up + side], arm.pose.bones[lo + side]
    S = mw @ ub.head
    l1, l2 = (mw @ ub.tail - S).length, (mw @ lb.tail - mw @ lb.head).length
    W = Vector(wrist)
    d = W - S
    dist = min(d.length, (l1 + l2) * 0.995)
    d.normalize()
    a = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist)
    h = math.sqrt(max(0.0, l1 * l1 - a * a))
    sv = Vector(hint) - S
    sv = (sv - d * sv.dot(d))
    sv = sv.normalized() if sv.length > 1e-5 else Vector((0, 0, -1))
    E = S + d * a + sv * h
    aim(arm, up + side, E)
    aim(arm, lo + side, S + d * dist)
    if hand:
        b = arm.pose.bones[hb + side]
        aim(arm, hb + side, (mw @ b.head) + Vector(hand))


def L(arm, x, y, z):
    """Avatar rig frame: x = its right, y = ahead, z = up from the feet."""
    upd()
    return arm.matrix_world @ Vector((x, y, z))


def EL(arm, x, y, z):
    """Enemy rig frame (enemies face -Y, their left is +X): x = its right, y = ahead, z = up. Includes the scale."""
    upd()
    return arm.matrix_world @ Vector((-x, -y, z))


def axis_x(arm):
    return (arm.matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized()


def bone_world(arm, bone, end="tail"):
    upd()
    pb = arm.pose.bones[bone]
    return arm.matrix_world @ (pb.tail if end == "tail" else pb.head)


def leg(arm, side, knee, foot, up="Upperleg.", lo="Lowerleg."):
    if up == "UpperLeg":  # enemy rigs: LeftUpperLeg / LeftLowerLeg
        aim(arm, side + "UpperLeg", knee)
        aim(arm, side + "LowerLeg", foot)
        return
    aim(arm, up + side, knee)
    aim(arm, lo + side, foot)


def lowest(objs):
    upd()
    z = 1e9
    for o in objs:
        if o.type == "MESH" and not o.hide_render:
            for c in o.bound_box:
                z = min(z, (o.matrix_world @ Vector(c)).z)
    return z


def ground_rig(arm, lift=0.0):
    """Drop (or raise) a rig so its lowest mesh corner sits `lift` above the floor."""
    dz = lowest(family(arm)) - lift
    arm.location.z -= dz
    upd()


# ---------------------------------------------------------------- looks
def face_image(name):
    return bpy.data.images.load(os.path.join(FACES, name + ".png"), check_existing=True)


def look(arm, face=None):
    fam = family(arm)
    base = None
    for o in fam:
        if o.type == "MESH" and o.material_slots and o.material_slots[0].material and o.material_slots[0].material.name.startswith("Starter"):
            base = o.material_slots[0].material
            break
    m = base.copy()
    m.name = arm.name + "_face"
    m.node_tree.nodes["Face Texture"].image = face_image(face)
    for o in fam:
        if o.type == "MESH" and o.material_slots and "Head" in o.name:
            keep = o.material_slots[0].material
            o.material_slots[0].link = "OBJECT"
            o.material_slots[0].material = m


def mat(name, rgb, rough=0.45, metal=0.0, emit=None, strength=0.0, alpha=1.0, trans=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if trans:
        b.inputs["Transmission Weight"].default_value = trans
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = strength
    return m


def box(name, lo, hi, material, parent=None, bevel=0.0):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    sx, sy, sz = (hi[0] - lo[0]), (hi[1] - lo[1]), (hi[2] - lo[2])
    for v in bm.verts:
        v.co = Vector((lo[0] + (v.co.x + 0.5) * sx, lo[1] + (v.co.y + 0.5) * sy, lo[2] + (v.co.z + 0.5) * sz))
    if bevel > 0:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=2, affect="EDGES")
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    me.materials.append(material)
    col.objects.link(o)
    if parent:
        o.parent = parent
    return o


def blob(name, loc, size, material):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=1.0)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new(name, me)
    me.materials.append(material)
    col.objects.link(o)
    o.location = Vector(loc)
    o.scale = Vector(size)
    return o


SNOW = (0.80, 0.89, 1.0)
M = {}


def mats():
    M["snow"] = mat("Snow", (0.86, 0.93, 1.0), rough=0.6)
    M["pine"] = mat("Pine", (0.03, 0.26, 0.10), rough=0.55)
    M["pine2"] = mat("Pine2", (0.05, 0.36, 0.14), rough=0.55)
    M["trunk"] = mat("Trunk", (0.25, 0.12, 0.05), rough=0.7)
    M["ice"] = mat("Ice", (0.45, 0.80, 1.0), rough=0.08, trans=0.55, emit=(0.3, 0.7, 1.0), strength=0.35)


def pine(x, y, h=9.0, w=4.6):
    """Blocky Roblox pine: trunk + 3 shrinking tiers, each with a snow cap."""
    t = box("Trunk", (x - 0.35 * w / 4.6, y - 0.35, 0), (x + 0.35 * w / 4.6, y + 0.35, h * 0.2), M["trunk"])
    tiers = 3
    for i in range(tiers):
        k = 1 - i / (tiers + 0.4)
        z0 = h * (0.16 + 0.26 * i)
        z1 = z0 + h * 0.3
        hw = w / 2 * k
        box("Tier", (x - hw, y - hw, z0), (x + hw, y + hw, z1), M["pine" if i % 2 == 0 else "pine2"], bevel=0.08)
        box("Cap", (x - hw * 0.92, y - hw * 0.92, z1 - 0.05), (x + hw * 0.92, y + hw * 0.92, z1 + 0.28), M["snow"], bevel=0.08)
    box("Top", (x - 0.4, y - 0.4, h * 0.94), (x + 0.4, y + 0.4, h * 1.08), M["snow"], bevel=0.06)


def crystal(x, y, h, tilt=(0, 0), spin=0):
    me = bpy.data.meshes.new("Crystal")
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=h * 0.16, radius2=h * 0.16, depth=h * 0.8)
    top = bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=h * 0.16, radius2=0.0, depth=h * 0.25)
    for v in top["verts"]:
        v.co.z += h * 0.525
    bmesh.ops.translate(bm, vec=Vector((0, 0, h * 0.4)), verts=bm.verts)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new("Crystal", me)
    me.materials.append(M["ice"])
    col.objects.link(o)
    o.location = (x, y, -0.2)
    o.rotation_euler = (math.radians(tilt[0]), math.radians(tilt[1]), math.radians(spin))
    return o


# ---------------------------------------------------------------- game models
PNG_INDEX = {}


def fix_images():
    """The asset .blends were saved on another PC: point missing textures at the same file name under Assets/."""
    if not PNG_INDEX:
        for root, _, files in os.walk(REPO + r"\Assets"):
            for fn in files:
                if fn.lower().endswith(".png"):
                    PNG_INDEX.setdefault(fn.lower(), os.path.join(root, fn))
    for im in bpy.data.images:
        if im.source != "FILE" or not im.filepath:
            continue
        p = bpy.path.abspath(im.filepath)
        if not os.path.exists(p):
            hit = PNG_INDEX.get(os.path.basename(p).lower())
            if hit:
                im.filepath = hit
                im.reload()


def append_objects(blend):
    with bpy.data.libraries.load(blend, link=False) as (src, dst):
        dst.objects = list(src.objects)
    fix_images()
    return [o for o in dst.objects if o]


def enemy(blend, arm_name, loc, yaw=0.0, scale=1.0):
    objs = append_objects(blend)
    arm = None
    for o in objs:
        if o.type == "ARMATURE" and (o.name == arm_name or o.name.startswith(arm_name + ".")):
            arm = o
    keep = [arm] + [o for o in objs if o.parent == arm]
    for o in keep:
        col.objects.link(o)
    for o in objs:
        if o not in keep:
            bpy.data.objects.remove(o)
    arm.location = Vector(loc)
    arm.rotation_euler = (0, 0, math.radians(yaw))
    arm.scale = (scale, scale, scale)
    for o in keep:
        if o.type == "MESH" and "EyeGlow" in o.name:
            for s in o.material_slots:
                s.link = "OBJECT"
                s.material = mat("EyeGlow", (1.0, 0.08, 0.05), emit=(1.0, 0.08, 0.04), strength=14)
    upd()
    return arm


RIBBON = {"Uncommon": (1.0, 0.72, 0.12), "Epic": (1.0, 0.72, 0.12), "Mythic": (1.0, 0.72, 0.12),
          "Legendary": (0.62, 0.02, 0.04), "Secret": (0.62, 0.02, 0.04)}


def present(rarity, loc, yaw=0.0, scale=1.0, tilt=(0.0, 0.0)):
    """A rarity present from Assets/Presents, origin at its bottom centre. Ribbon colours as set in Studio."""
    objs = append_objects(REPO + r"\Assets\Presents\SM_Present_%s.blend" % rarity)
    root = bpy.data.objects.new("Present_" + rarity, None)
    col.objects.link(root)
    for o in objs:
        if o.type == "MESH" and ("Wrap" in o.name or "Ribbon" in o.name) and "Studs" not in o.name:
            col.objects.link(o)
            o.parent = root
            if "Ribbon" in o.name:
                rgb = RIBBON.get(rarity, (0.95, 0.95, 0.97))
                m = mat("Ribbon_" + rarity, rgb, rough=0.3, metal=0.35 if rgb[0] > 0.9 and rgb[2] < 0.5 else 0.0)
                for s in o.material_slots:
                    s.link = "OBJECT"
                    s.material = m
        else:
            bpy.data.objects.remove(o)
    root.location = Vector(loc)
    root.rotation_euler = (math.radians(tilt[0]), math.radians(tilt[1]), math.radians(yaw))
    root.scale = (scale, scale, scale)
    upd()
    return root


def present_height(root):
    upd()
    zs = []
    for o in root.children:
        zs += [(o.matrix_world @ Vector(c)).z for c in o.bound_box]
    return max(zs) - min(zs)


def glow_light(loc, rgb, power=600, radius=1.2):
    l = bpy.data.lights.new("Glow", "POINT")
    l.color = rgb
    l.energy = power
    l.shadow_soft_size = radius
    o = bpy.data.objects.new("Glow", l)
    col.objects.link(o)
    o.location = Vector(loc)
    return o


# ---------------------------------------------------------------- set
def camera(loc, target, lens=50):
    cam = bpy.data.objects["Camera"]
    cam.location = Vector(loc)
    d = Vector(target) - Vector(loc)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens
    upd()


def hide(*names):
    for n in names:
        o = bpy.data.objects.get(n)
        if o:
            o.hide_render = True
            o.hide_viewport = True


def shadow(i, loc, scale):
    o = bpy.data.objects[("Fake Shadow", "Fake Shadow.001", "Fake Shadow.002")[i]]
    o.location = (loc[0], loc[1], 0.006 + i * 0.001)
    o.scale = (scale, scale, scale)
    o.hide_render = False


def ground(color):
    m = bpy.data.materials["Baseplate"]
    for n in m.node_tree.nodes:
        if n.type == "GROUP" and n.inputs.get("Color") and not n.inputs["Color"].is_linked:
            n.inputs["Color"].default_value = (*color, 1)
        if n.type == "RGB":
            n.outputs[0].default_value = (*color, 1)


def mark(name, p):
    upd()
    v = world_to_camera_view(sc, bpy.data.objects["Camera"], Vector(p))
    MARKS[name] = [round(v.x * 1920, 1), round((1 - v.y) * 1080, 1)]


man = bpy.data.objects["Starter Man Rig"]
woman = bpy.data.objects["Starter Woman Rig"]
hide("Suzanne")
for i in range(3):
    bpy.data.objects[("Fake Shadow", "Fake Shadow.001", "Fake Shadow.002")[i]].hide_render = True
woman.location = (0, 900, -60)
for o in family(woman):
    o.hide_render = True
mats()
ground(SNOW)


def run_legs(arm, stride=1.0):
    """Mid-sprint: right knee up in front, left leg pushing off behind."""
    s = stride
    leg(arm, "R", L(arm, 0.42, 0.72 * s, 1.38), L(arm, 0.42, 0.55 * s, 0.42))
    leg(arm, "L", L(arm, -0.42, -0.38 * s, 1.08), L(arm, -0.42, -1.12 * s, 0.62))


def overhead(arm, root, rarity, scale, fwd=0.15):
    """The present lifted over the head on straight arms (the present sits on the palms, its base in the hair)."""
    top = bone_world(arm, "Head", "tail")
    right = (L(arm, 1, 0, 0) - L(arm, 0, 0, 0)).normalized()
    ahead = (L(arm, 0, 1, 0) - L(arm, 0, 0, 0)).normalized()
    base = top + ahead * fwd + Vector((0, 0, 0.2))
    root.location = base
    upd()
    for s, k in (("R", 1), ("L", -1)):
        sh = bone_world(arm, "Upperarm." + s, "head")
        wrist = base + right * k * 0.95 * scale / 0.8 + Vector((0, 0, -0.12))
        reach(arm, s, wrist, sh + right * k * 1.2 + Vector((0, 0, 0.3)) - ahead * 0.3, hand=(0, 0, 1))
    return base


def hug(arm, root, scale):
    """The present held tight against the chest, forearms wrapped round its sides."""
    ahead = (L(arm, 0, 1, 0) - L(arm, 0, 0, 0)).normalized()
    right = (L(arm, 1, 0, 0) - L(arm, 0, 0, 0)).normalized()
    chest = bone_world(arm, "Uppertorso", "head")
    h = present_height(root)
    root.location = chest + ahead * (0.55 + 1.3 * scale) + Vector((0, 0, -h * 0.55))
    upd()
    c = root.location + Vector((0, 0, h * 0.5))
    hw = 1.35 * scale
    for s, k in (("R", 1), ("L", -1)):
        sh = bone_world(arm, "Upperarm." + s, "head")
        wrist = c + right * k * (hw + 0.05) + ahead * 0.15
        reach(arm, s, wrist, sh + right * k * 1.0 - ahead * 0.4 + Vector((0, 0, -0.6)), hand=tuple(-right * k + ahead * 0.6))


# ---------------------------------------------------------------- scenes
def scene_polar():
    """DON'T GET CAUGHT! The Evil Polar Bear (Plot 8, Godly) lunges for a thief who runs at the camera with a Godly present over his head."""
    fk_only(man)
    look(man, face="scared")
    place(man, (2.9, -8.6, 0), 38)
    aim(man, "Lowertorso", L(man, 0, 0.3, 2.92))
    run_legs(man, 1.2)
    pr = present("Godly", (0, 0, 0), yaw=-30, scale=0.8)
    overhead(man, pr, "Godly", 0.8)
    turn(man, "Head", (0, 0, 1), -62)
    ground_rig(man, 0.25)
    # re-place the present after the drop
    overhead(man, pr, "Godly", 0.8)

    bear = enemy(ENEMY + r"\Enemy_PolarBear\SK_Enemy_PolarBear.blend", "PB_SK_Enemy_PolarBear", (-4.6, 3.6, 0), yaw=28, scale=1.9)
    X = axis_x(bear)
    turn(bear, "LowerTorso", X, 14)
    turn(bear, "UpperTorso", X, 12)
    turn(bear, "Head", X, -16)
    turn(bear, "Jaw", X, 34)
    target = bone_world(man, "Uppertorso", "tail")
    for side, k in (("Right", 1), ("Left", -1)):
        sh = bone_world(bear, side + "UpperArm", "head")
        goal = target + Vector((0, 0, 2.2 + 1.2 * (k < 0))) + (EL(bear, k * 1.2, 0, 0) - EL(bear, 0, 0, 0))
        reach(bear, side, sh + (goal - sh).normalized() * 30, sh + Vector((0, 0, -2)) + (EL(bear, k * 2, 0, 0) - EL(bear, 0, 0, 0)),
              hand=tuple((goal - sh).normalized() + Vector((0, 0, -0.3))), up="UpperArm", lo="LowerArm", hb="Hand")
    leg(bear, "Left", EL(bear, -0.9, 0.9, 1.75), EL(bear, -0.9, 0.7, 0.5), up="UpperLeg", lo="LowerLeg")
    leg(bear, "Right", EL(bear, 0.9, -0.7, 1.75), EL(bear, 0.9, -1.4, 0.75), up="UpperLeg", lo="LowerLeg")
    ground_rig(bear, 0.0)

    for r, p, yw, s in (("Legendary", (-8.2, 6.5, 0), 25, 0.75), ("Mythic", (-6.4, 9.0, 0), -15, 0.7), ("Epic", (2.8, 9.5, 0), 40, 0.65)):
        present(r, p, yaw=yw, scale=s)
    for x, y, h in ((-24, 34, 13), (-14, 40, 11), (-5, 46, 12), (9, 38, 14), (19, 30, 11), (28, 44, 13), (-30, 22, 10), (15, 55, 12)):
        pine(x, y, h, h * 0.5)
    for x, y, r in ((-11, 12, 2.4), (8, 14, 2.0), (12, 3, 1.4), (-15, 26, 3.0)):
        blob("Mound", (x, y, -r * 0.45), (r * 1.6, r, r), M["snow"])
    glow_light(pr.location + Vector((0, -1.5, 1.2)), (1.0, 0.85, 0.5), 450)
    shadow(0, (man.location.x, man.location.y), 1.8)
    shadow(1, (bear.location.x, bear.location.y), 3.2)
    camera((0.6, -23.0, 1.6), (-0.4, 0, 7.2), 26)
    mark("present", pr.location + Vector((0, 0, present_height(pr) * 0.5)))
    mark("present_top", pr.location + Vector((0, 0, present_height(pr))))
    mark("head", bone_world(man, "Head", "tail"))
    mark("enemy_head", bone_world(bear, "Head", "tail"))
    mark("enemy_hand", bone_world(bear, "RightHand", "tail"))


def scene_penguins():
    """RUN! The Penguin Squad (Plot 2) waddles after a thief hugging a present."""
    fk_only(man)
    look(man, face="scared")
    place(man, (3.2, -4.0, 0), 28)
    aim(man, "Lowertorso", L(man, 0, 0.22, 2.92))
    run_legs(man, 1.15)
    pr = present("Legendary", (0, 0, 0), yaw=10, scale=0.55)
    hug(man, pr, 0.55)
    turn(man, "Head", (0, 0, 1), -18)
    ground_rig(man, 0.3)
    hug(man, pr, 0.55)

    lead = enemy(ENEMY + r"\Enemy_Penguin\SK_Enemy_Penguin.blend", "PG_SK_Enemy_Penguin", (-1.6, 0.6, 0), yaw=38, scale=1.25)
    squad = [lead]
    spots = [(-5.4, 3.6, 30), (-0.6, 5.2, 44), (-9.2, 6.4, 26), (-4.2, 8.6, 36)]
    for i, (x, y, yw) in enumerate(spots):
        c = clone(lead, "Penguin%d" % i)
        c.location = (x, y, 0)
        c.rotation_euler = (0, 0, math.radians(yw))
        squad.append(c)
    upd()
    for i, p in enumerate(squad):
        X = axis_x(p)
        names = [b.name for b in p.pose.bones]
        turn(p, "LowerTorso", X, 10 + 4 * (i % 2))
        if "Jaw" in names:
            turn(p, "Jaw", X, 30)
        for side, k in (("Right", 1), ("Left", -1)):
            sh = bone_world(p, side + "UpperArm", "head")
            out = (EL(p, k * 1.0, 0, 0) - EL(p, 0, 0, 0))
            back = (EL(p, 0, -1, 0) - EL(p, 0, 0, 0))
            tip = sh + out * 1.3 + back * 0.5 + Vector((0, 0, 1.6 + 0.4 * ((i + (k > 0)) % 2)))
            aim(p, side + "UpperArm", tip)
            aim(p, side + "LowerArm", tip + (tip - sh).normalized())
        a, b = (1, -1) if i % 2 == 0 else (-1, 1)
        leg(p, "Left", EL(p, -0.5, 0.45 * a, 1.0), EL(p, -0.5, 0.6 * a, 0.2), up="UpperLeg", lo="LowerLeg")
        leg(p, "Right", EL(p, 0.5, 0.45 * b, 1.0), EL(p, 0.5, 0.6 * b, 0.2), up="UpperLeg", lo="LowerLeg")
        ground_rig(p, 0.35 if i == 0 else 0.0)
        shadow(1 if i == 0 else 2, (p.location.x, p.location.y), 1.6) if i < 2 else None

    for x, y, h, t, sp in ((-14, 10, 6.5, (8, -10), 10), (-12.2, 11.5, 4.0, (-14, 6), 40), (11, 12, 7.5, (-6, 12), 20), (12.8, 10.6, 4.4, (12, 0), 5),
                           (-20, 24, 9, (0, 8), 0), (21, 26, 8, (6, -8), 30), (4, 30, 10, (0, 0), 15)):
        crystal(x, y, h, t, sp)
    for x, y, h in ((-26, 40, 12), (-15, 46, 13), (14, 44, 12), (26, 36, 11), (2, 52, 14)):
        pine(x, y, h, h * 0.5)
    for x, y, r in ((-8, 14, 2.0), (7, 9, 1.4), (14, -1, 1.2)):
        blob("Mound", (x, y, -r * 0.45), (r * 1.6, r, r), M["snow"])
    present("Rare", (-11.5, 4.5, 0), yaw=30, scale=0.6)
    present("Uncommon", (-13.2, 6.8, 0), yaw=-10, scale=0.55)
    glow_light(pr.location + Vector((0, -2.2, 1.0)), (1.0, 0.75, 0.55), 350)
    shadow(0, (man.location.x, man.location.y), 1.8)
    camera((0.4, -17.5, 1.3), (-0.8, 0, 3.7), 30)
    mark("present", pr.location + Vector((0, 0, present_height(pr) * 0.5)))
    mark("head", bone_world(man, "Head", "tail"))
    mark("enemy_head", bone_world(lead, "Head", "tail"))
    for i, p in enumerate(squad):
        mark("peng%d" % i, bone_world(p, "Head", "tail"))


def scene_walrus():
    """CELESTIAL PRESENT: a giant Evil Walrus (Plot 11) raises both fists over a grinning thief who shows off his Celestial present."""
    fk_only(man)
    look(man, face="grin")
    place(man, (3.0, -9.0, 0), -22)
    aim(man, "Lowertorso", L(man, 0, -0.06, 2.92))
    leg(man, "R", L(man, 0.55, 0.2, 1.05), L(man, 0.62, 0.25, 0.1))
    leg(man, "L", L(man, -0.55, -0.15, 1.05), L(man, -0.62, -0.2, 0.1))
    ground_rig(man, 0.0)
    pr = present("Celestial", (0, 0, 0), yaw=-24, scale=0.62)
    # held out at the camera with both hands
    ahead = (L(man, 0, 1, 0) - L(man, 0, 0, 0)).normalized()
    right = (L(man, 1, 0, 0) - L(man, 0, 0, 0)).normalized()
    chest = bone_world(man, "Uppertorso", "head")
    h = present_height(pr)
    pr.location = chest + ahead * 1.45 + Vector((0, 0, -2.1))
    upd()
    c = pr.location + Vector((0, 0, h * 0.5))
    for s, k in (("R", 1), ("L", -1)):
        sh = bone_world(man, "Upperarm." + s, "head")
        reach(man, s, c + right * k * (1.35 * 0.62 + 0.08) - ahead * 0.2, sh + right * k * 1.0 + Vector((0, 0, -0.8)), hand=tuple(-right * k + ahead))
    turn(man, "Head", (0, 0, 1), 10)

    wal = enemy(ENEMY + r"\Enemy_Walrus\SK_Enemy_Walrus.blend", "WA_SK_Enemy_Walrus", (-2.8, 7.0, 0), yaw=12, scale=1.12)
    X = axis_x(wal)
    turn(wal, "LowerTorso", X, 8)
    turn(wal, "UpperTorso", X, 10)
    turn(wal, "Head", X, -6)
    if "Jaw" in [b.name for b in wal.pose.bones]:
        turn(wal, "Jaw", X, 30)
    for side, k in (("Right", 1), ("Left", -1)):
        sh = bone_world(wal, side + "UpperArm", "head")
        out = (EL(wal, k, 0, 0) - EL(wal, 0, 0, 0)).normalized()
        fwd = (EL(wal, 0, 1, 0) - EL(wal, 0, 0, 0)).normalized()
        elbow = sh + out * 4.5 + Vector((0, 0, 3.0)) + fwd * 1.0
        fist = sh + out * 3.0 + Vector((0, 0, 8.5)) + fwd * 2.5
        aim(wal, side + "UpperArm", elbow)
        aim(wal, side + "LowerArm", fist)
        aim(wal, side + "Hand", fist + Vector((0, 0, 3)) + fwd)
    leg(wal, "Left", EL(wal, -1.5, 0.6, 3.0), EL(wal, -1.6, 0.8, 0.5), up="UpperLeg", lo="LowerLeg")
    leg(wal, "Right", EL(wal, 1.5, -0.4, 3.0), EL(wal, 1.6, -0.6, 0.5), up="UpperLeg", lo="LowerLeg")
    ground_rig(wal, 0.0)

    for r, p, yw, s in (("Divine", (-9.5, 5.0, 0), 20, 0.72), ("Ancient", (-12.0, 8.0, 0), -20, 0.7), ("Secret", (5.5, 9.0, 0), 35, 0.68), ("Godly", (8.5, 6.0, 0), -30, 0.62)):
        present(r, p, yaw=yw, scale=s)
    for x, y, h in ((-28, 34, 14), (-18, 44, 13), (16, 40, 14), (27, 30, 12), (6, 56, 15), (-6, 60, 13)):
        pine(x, y, h, h * 0.5)
    for x, y, r in ((-14, 14, 2.6), (12, 15, 2.2), (14, 2, 1.3)):
        blob("Mound", (x, y, -r * 0.45), (r * 1.6, r, r), M["snow"])
    glow_light(pr.location + Vector((0, -2.0, h * 0.5)), (1.0, 0.8, 0.95), 500)
    shadow(0, (man.location.x, man.location.y), 1.8)
    shadow(1, (wal.location.x, wal.location.y), 6.0)
    camera((1.4, -19.0, 0.4), (0.0, 0, 9.5), 20)
    mark("present", pr.location + Vector((0, 0, h * 0.5)))
    mark("head", bone_world(man, "Head", "tail"))
    mark("enemy_head", bone_world(wal, "Head", "tail"))


{"polar": scene_polar, "penguins": scene_penguins, "walrus": scene_walrus}[SCENE]()

# ---------------------------------------------------------------- render
sc.render.engine = "CYCLES"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.render.film_transparent = True
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1920, 1080, PCT
try:
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for t in ("HIP", "OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = t
        except Exception:
            continue
        prefs.get_devices()
        if any(d.type == t for d in prefs.devices):
            for d in prefs.devices:
                d.use = d.type == t
            sc.cycles.device = "GPU"
            print("DEVICE", t)
            break
except Exception as e:
    print("cpu render", e)
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"
sc.render.filepath = OUT
with open(os.path.splitext(OUT)[0] + ".json", "w") as f:
    json.dump(MARKS, f, indent=1)
bpy.ops.render.render(write_still=True)
print("RENDERED", OUT, json.dumps(MARKS))
