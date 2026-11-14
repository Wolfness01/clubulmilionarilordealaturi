# gear_lib.py (Steal a Present!, 2026-11-14): shared helpers for the low-poly block-style builds
# (equipment and rigged enemies). Same conventions as Equip_Snowmobile/build_snowmobile.py:
# 1 Blender unit = 1 stud, models face Blender -Y (forward in Studio), origin at the bottom centre,
# one palette texture (8 px per colour, sampled with 'Closest'), FBX Forward -Z / Up Y / FBX_SCALE_ALL.
# Studio axes of a Blender point (x, y, z) = (-x, z, y).
#
# Use from a build script run headless:
#   blender --background --factory-startup --python build_<item>.py
import bpy, bmesh, math, os, json
from mathutils import Vector, Euler, Matrix

REPO = r"C:\Users\adria\Desktop\RBX\Steal a present!"
RENDERS = os.path.join(REPO, "Renders")


def studio(p):
    return [round(-p[0], 3), round(p[2], 3), round(p[1], 3)]


# ------------------------------------------------------------------ geometry
class Builder:
    """Collects bmesh pieces per output object, each face UV'd onto a palette colour."""

    def __init__(self, palette):
        self.pal = palette
        self.meshes = {}

    def _bm(self, obj):
        if obj not in self.meshes:
            bm = bmesh.new()
            bm.loops.layers.uv.new("UVMap")
            self.meshes[obj] = bm
        return self.meshes[obj]

    def _place(self, t, c, rot):
        m = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
        bmesh.ops.transform(t, matrix=Matrix.Translation(Vector(c)) @ m, verts=t.verts)

    def _merge(self, obj, t, col):
        bm = self._bm(obj)
        uvl = bm.loops.layers.uv.active
        vm = {v: bm.verts.new(v.co) for v in t.verts}
        for f in t.faces:
            try:
                nf = bm.faces.new([vm[v] for v in f.verts])
            except ValueError:
                continue
            for l in nf.loops:
                l[uvl].uv = ((col + 0.5) / len(self.pal), 0.5)
        t.free()

    def box(self, obj, c, s, col, rot=(0, 0, 0), bev=None):
        t = bmesh.new()
        bmesh.ops.create_cube(t, size=1.0)
        bmesh.ops.scale(t, vec=Vector(s), verts=t.verts)
        b = bev if bev is not None else min(0.06, min(s) * 0.15)
        if b and b > 0:
            bmesh.ops.bevel(t, geom=list(t.verts) + list(t.edges), offset=min(b, min(s) * 0.45), segments=1,
                            affect='EDGES', profile=0.5)
        self._place(t, c, rot)
        self._merge(obj, t, col)

    def profile(self, obj, pts_yz, x0, x1, col, rot=(0, 0, 0), center=(0, 0, 0)):
        """Side profile in the YZ plane (counter-clockwise seen from +X), extruded across x0..x1."""
        t = bmesh.new()
        a = [t.verts.new((x0, y, z)) for y, z in pts_yz]
        b = [t.verts.new((x1, y, z)) for y, z in pts_yz]
        t.faces.new(a)
        t.faces.new(list(reversed(b)))
        n = len(a)
        for i in range(n):
            t.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
        self._place(t, center, rot)
        self._merge(obj, t, col)

    def cyl(self, obj, c, r, depth, col, axis='Z', r2=None, segs=10, rot=(0, 0, 0)):
        t = bmesh.new()
        bmesh.ops.create_cone(t, cap_ends=True, cap_tris=False, segments=segs, radius1=r,
                              radius2=r if r2 is None else r2, depth=depth)
        if axis == 'X':
            bmesh.ops.rotate(t, cent=Vector(), matrix=Matrix.Rotation(math.radians(90), 4, 'Y'), verts=t.verts)
        elif axis == 'Y':
            bmesh.ops.rotate(t, cent=Vector(), matrix=Matrix.Rotation(math.radians(90), 4, 'X'), verts=t.verts)
        self._place(t, c, rot)
        self._merge(obj, t, col)

    def ball(self, obj, c, r, col, segs=10, rings=6, scale=(1, 1, 1), rot=(0, 0, 0)):
        t = bmesh.new()
        bmesh.ops.create_uvsphere(t, u_segments=segs, v_segments=rings, radius=r)
        bmesh.ops.scale(t, vec=Vector(scale), verts=t.verts)
        self._place(t, c, rot)
        self._merge(obj, t, col)

    def strut(self, obj, p0, p1, w, col, h=None):
        """Box from p0 to p1 with a w x h (default square) cross-section."""
        p0, p1 = Vector(p0), Vector(p1)
        d = p1 - p0
        t = bmesh.new()
        bmesh.ops.create_cube(t, size=1.0)
        bmesh.ops.scale(t, vec=Vector((w, h or w, d.length)), verts=t.verts)
        rot = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix().to_4x4()
        bmesh.ops.transform(t, matrix=Matrix.Translation((p0 + p1) / 2) @ rot, verts=t.verts)
        self._merge(obj, t, col)

    def tube(self, obj, p0, p1, r, col, segs=8, r2=None):
        """Cylinder from p0 to p1."""
        p0, p1 = Vector(p0), Vector(p1)
        d = p1 - p0
        t = bmesh.new()
        bmesh.ops.create_cone(t, cap_ends=True, cap_tris=False, segments=segs, radius1=r,
                              radius2=r if r2 is None else r2, depth=d.length)
        rot = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix().to_4x4()
        bmesh.ops.transform(t, matrix=Matrix.Translation((p0 + p1) / 2) @ rot, verts=t.verts)
        self._merge(obj, t, col)


# ------------------------------------------------------------------ material
def palette_material(name, pal, folder, rough=0.6):
    sw = 8
    img = bpy.data.images.new("T_" + name, len(pal) * sw, 8)
    px = []
    for _ in range(8):
        for x in range(len(pal) * sw):
            c = pal[x // sw]
            px += [c[0] / 255, c[1] / 255, c[2] / 255, 1.0]
    img.pixels = px
    img.filepath_raw = os.path.join(folder, "T_" + name + ".png")
    img.file_format = 'PNG'
    img.save()
    mat = bpy.data.materials.new("M_" + name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tex = nt.nodes.new('ShaderNodeTexImage')
    tex.image = img
    tex.interpolation = 'Closest'
    nt.links.new(tex.outputs[0], bsdf.inputs[0])
    bsdf.inputs['Roughness'].default_value = rough
    return mat


def _tris(me):
    return sum(len(p.vertices) - 2 for p in me.polygons)


def _bounds(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return lo, hi


# ------------------------------------------------------------------ equipment (static meshes)
def finish_static(b, item, folder, main, meta=None, hinges=None):
    """Builds the objects, drops everything so the main mesh rests on z = 0, saves .blend + .fbx and
    <item>_info.json (sizes, tris, hinges in Blender + Studio axes, riding layout). Returns objects."""
    os.makedirs(folder, exist_ok=True)
    mat = palette_material(item, b.pal, folder)
    col = bpy.data.collections.new("Equip_" + item)
    bpy.context.scene.collection.children.link(col)
    minz = min(v.co.z for bm in b.meshes.values() for v in bm.verts)   # every part (legs, wheels) rests on z 0
    objs, parts, total = [], {}, 0
    for name, bm in b.meshes.items():
        for v in bm.verts:
            v.co.z -= minz
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0005)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        me.materials.append(mat)
        ob = bpy.data.objects.new(name, me)
        col.objects.link(ob)
        objs.append(ob)
        tris = _tris(me)
        total += tris
        lo, hi = _bounds([ob])
        parts[name] = {"tris": tris, "size_blender": [round(v, 3) for v in (hi - lo)],
                       "center_blender": [round(v, 3) for v in (hi + lo) / 2],
                       "center_studio": studio((hi + lo) / 2)}
    lo, hi = _bounds(objs)
    info = {"item": item, "total_tris": total, "size_blender": [round(v, 3) for v in (hi - lo)],
            "z_shift": round(-minz, 3), "parts": parts}
    if hinges:
        info["hinges"] = {k: {"blender": [round(c, 3) for c in (Vector(v) - Vector((0, 0, minz)))],
                              "studio": studio(Vector(v) - Vector((0, 0, minz)))} for k, v in hinges.items()}
    if meta:
        info["layout"] = meta
        info["layout_note"] = "layout z values are build coordinates: add z_shift for the exported model (hinges are already shifted)"
    with open(os.path.join(folder, item + "_info.json"), "w") as f:
        json.dump(info, f, indent=1)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(folder, main + ".blend"))
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.export_scene.fbx(filepath=os.path.join(folder, main + ".fbx"), use_selection=True,
                             axis_forward='-Z', axis_up='Y', apply_scale_options='FBX_SCALE_ALL',
                             object_types={'MESH'}, add_leaf_bones=False, path_mode='COPY', embed_textures=True)
    print("REPORT", item, "tris", total, "size", info["size_blender"])
    return objs


# ------------------------------------------------------------------ enemies (rigid rig, one mesh per bone)
def build_rig(name, bones, parts_by_bone, pal, folder):
    """bones = [(bone, parent, head, tail)], parts_by_bone = {bone: Builder object name} (the Builder must
    use the bone names as object names). Creates SK_Enemy_<name> armature + one mesh per bone (named exactly
    like the bone, vertex group = bone, armature modifier). Returns (armature, meshes)."""
    mat = palette_material(name, pal, folder, rough=0.8)
    col = bpy.data.collections.new("Enemy_" + name)
    bpy.context.scene.collection.children.link(col)
    ad = bpy.data.armatures.new("SK_Enemy_" + name)
    arm = bpy.data.objects.new("SK_Enemy_" + name, ad)
    col.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    for n, p, h, t in bones:
        e = ad.edit_bones.new(n)
        e.head = h
        e.tail = t
        if p:
            e.parent = ad.edit_bones[p]
            e.use_connect = False
    bpy.ops.object.mode_set(mode='OBJECT')
    meshes = []
    for bone, bm in parts_by_bone.meshes.items():
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0005)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
        me = bpy.data.meshes.new(bone)
        bm.to_mesh(me)
        bm.free()
        me.materials.append(mat)
        ob = bpy.data.objects.new(bone, me)
        col.objects.link(ob)
        ob.parent = arm
        vg = ob.vertex_groups.new(name=bone)
        vg.add(list(range(len(me.vertices))), 1.0, 'REPLACE')
        md = ob.modifiers.new('Armature', 'ARMATURE')
        md.object = arm
        meshes.append(ob)
    return arm, meshes


def finish_rig(name, arm, meshes, folder, meta=None):
    os.makedirs(folder, exist_ok=True)
    total = sum(_tris(o.data) for o in meshes)
    lo, hi = _bounds(meshes)
    per = {o.name: _tris(o.data) for o in meshes}
    info = {"enemy": name, "total_tris": total, "height": round(hi.z - lo.z, 3),
            "size_blender": [round(v, 3) for v in (hi - lo)], "tris_per_part": per,
            "bones": [b.name for b in arm.data.bones]}
    if meta:
        info["notes"] = meta
    with open(os.path.join(folder, name + "_info.json"), "w") as f:
        json.dump(info, f, indent=1)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(folder, "SK_Enemy_" + name + ".blend"))
    bpy.ops.object.select_all(action='DESELECT')
    arm.select_set(True)
    for o in meshes:
        o.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.export_scene.fbx(filepath=os.path.join(folder, "SK_Enemy_" + name + ".fbx"), use_selection=True,
                             axis_forward='-Z', axis_up='Y', apply_scale_options='FBX_SCALE_ALL',
                             object_types={'MESH', 'ARMATURE'}, add_leaf_bones=False, path_mode='COPY',
                             embed_textures=True, bake_anim=False)
    print("REPORT", name, "tris", total, "height", info["height"], "size", info["size_blender"])
    return info


def biped_bones(hip_z, shoulder_z, neck_z, head_top, hip_x, shoulder_x, knee_z, ankle_z, elbow_z, wrist_z,
                hand_end_z, extra=()):
    """Standard R15 bone chain (Left = +X), like the existing enemies. extra = more (name, parent, head, tail)."""
    bones = [
        ('Root', None, (0, 0, 0), (0, 0, 0.6)),
        ('HumanoidRootNode', 'Root', (0, 0, hip_z), (0, 0, hip_z + 0.6)),
        ('LowerTorso', 'HumanoidRootNode', (0, 0, hip_z), (0, 0, hip_z + 0.9)),
        ('UpperTorso', 'LowerTorso', (0, 0, hip_z + 0.9), (0, 0, neck_z)),
        ('Head', 'UpperTorso', (0, 0, neck_z), (0, 0, head_top)),
    ]
    for side, sx in (('Left', 1), ('Right', -1)):
        bones += [
            (side + 'UpperArm', 'UpperTorso', (shoulder_x * sx, 0, shoulder_z), (shoulder_x * sx, 0, elbow_z)),
            (side + 'LowerArm', side + 'UpperArm', (shoulder_x * sx, 0, elbow_z), (shoulder_x * sx, 0, wrist_z)),
            (side + 'Hand', side + 'LowerArm', (shoulder_x * sx, 0, wrist_z), (shoulder_x * sx, 0, hand_end_z)),
            (side + 'UpperLeg', 'LowerTorso', (hip_x * sx, 0, hip_z), (hip_x * sx, 0, knee_z)),
            (side + 'LowerLeg', side + 'UpperLeg', (hip_x * sx, 0, knee_z), (hip_x * sx, 0, ankle_z)),
            (side + 'Foot', side + 'LowerLeg', (hip_x * sx, 0, ankle_z), (hip_x * sx, -0.3, 0.02)),
        ]
    return bones + list(extra)


def quad_bones(body_z, front_y, back_y, leg_x, knee_z, ankle_z, chest_y, head_y, head_z, extra=()):
    """Four-legged rig on R15 names: UpperTorso = chest/front, LowerTorso = hips/rear, arms = front legs,
    legs = back legs (so the R15 animator's arm/leg swing becomes a gait)."""
    bones = [
        ('Root', None, (0, 0, 0), (0, 0, 0.6)),
        ('HumanoidRootNode', 'Root', (0, 0, body_z), (0, 0, body_z + 0.6)),
        ('LowerTorso', 'HumanoidRootNode', (0, 0, body_z), (0, back_y, body_z)),
        ('UpperTorso', 'LowerTorso', (0, 0, body_z), (0, chest_y, body_z + 0.2)),
        ('Head', 'UpperTorso', (0, chest_y, body_z + 0.4), (0, head_y, head_z)),
    ]
    for side, sx in (('Left', 1), ('Right', -1)):
        bones += [
            (side + 'UpperArm', 'UpperTorso', (leg_x * sx, front_y, body_z - 0.3), (leg_x * sx, front_y, knee_z)),
            (side + 'LowerArm', side + 'UpperArm', (leg_x * sx, front_y, knee_z), (leg_x * sx, front_y, ankle_z)),
            (side + 'Hand', side + 'LowerArm', (leg_x * sx, front_y, ankle_z), (leg_x * sx, front_y - 0.3, 0.02)),
            (side + 'UpperLeg', 'LowerTorso', (leg_x * sx, back_y, body_z - 0.3), (leg_x * sx, back_y, knee_z)),
            (side + 'LowerLeg', side + 'UpperLeg', (leg_x * sx, back_y, knee_z), (leg_x * sx, back_y, ankle_z)),
            (side + 'Foot', side + 'LowerLeg', (leg_x * sx, back_y, ankle_z), (leg_x * sx, back_y - 0.3, 0.02)),
        ]
    return bones + list(extra)


# ------------------------------------------------------------------ shop render
def shop_render(objs, path, yaw=-35, pitch=24, size=1024, margin=1.12, lens=50):
    """Transparent square render, three-quarter view from the front-left (the model faces -Y), soft light.
    Auto-framed from the objects' bounds."""
    scene = bpy.context.scene
    engines = [i.identifier for i in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
    for eng in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        if eng in engines:
            scene.render.engine = eng
            break
    scene.render.resolution_x = size
    scene.render.resolution_y = size
    scene.render.film_transparent = True
    try:
        scene.view_settings.view_transform = 'Standard'
    except TypeError:
        pass
    world = scene.world or bpy.data.worlds.new("World")
    scene.world = world
    world.use_nodes = True
    bg = next(n for n in world.node_tree.nodes if n.type == 'BACKGROUND')
    bg.inputs[0].default_value = (0.92, 0.94, 1.0, 1)
    bg.inputs[1].default_value = 1.05
    for name, rot, energy in (("Key", (50, 10, -35), 3.2), ("Fill", (60, -10, 140), 1.0)):
        ld = bpy.data.lights.new(name, 'SUN')
        ld.energy = energy
        ld.angle = math.radians(12)
        lo_ = bpy.data.objects.new(name, ld)
        lo_.rotation_euler = [math.radians(a) for a in rot]
        scene.collection.objects.link(lo_)
    bpy.context.view_layer.update()   # moved / copied objects need fresh world matrices for the framing
    lo, hi = _bounds(objs)
    center = (lo + hi) / 2
    radius = (hi - lo).length / 2
    # orthographic camera framed tightly on the projected bounding box (long items fill the square too)
    cam_data = bpy.data.cameras.new("ShopCam")
    cam_data.type = 'ORTHO'
    cam = bpy.data.objects.new("ShopCam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    y, p = math.radians(yaw), math.radians(pitch)
    direction = Vector((math.sin(y) * math.cos(p), -math.cos(y) * math.cos(p), math.sin(p)))
    rotq = (-direction).to_track_quat('-Z', 'Y')
    inv = rotq.to_matrix().inverted()
    corners = [Vector((x, yy, z)) for x in (lo.x, hi.x) for yy in (lo.y, hi.y) for z in (lo.z, hi.z)]
    local = [inv @ (c - center) for c in corners]
    minx, maxx = min(v.x for v in local), max(v.x for v in local)
    miny, maxy = min(v.y for v in local), max(v.y for v in local)
    mid = rotq.to_matrix() @ Vector(((minx + maxx) / 2, (miny + maxy) / 2, 0))
    cam_data.ortho_scale = max(maxx - minx, maxy - miny) * margin
    cam.location = center + mid + direction * (radius * 3 + 10)
    cam_data.clip_end = radius * 8 + 50
    cam.rotation_mode = 'QUATERNION'
    cam.rotation_quaternion = rotq
    os.makedirs(os.path.dirname(path), exist_ok=True)
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print("RENDER", path)
