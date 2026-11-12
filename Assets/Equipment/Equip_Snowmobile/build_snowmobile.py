# Snowmobile equipment (Steal a Present!, 2026-11-10). Same build style as ../Equip_Vehicles/build_vehicles.py:
# low-poly boxes / profiles / cylinders, one palette texture, faces Blender -Y (forward in Studio),
# origin at the bottom centre, 1 unit = 1 stud. Run headless:
#   blender --background --python build_snowmobile.py
# Output (this folder): SM_Equip_Snowmobile.fbx/.blend, T_Snowmobile.png, Render_Snowmobile*.png
#
# Meshes in the FBX:
#   SM_Equip_Snowmobile             body, skis, track, seat, handlebar, footboards, rear rack + present
#   SM_Equip_Snowmobile_Windshield  set Material = Glass, Transparency ~0.4 in Studio
#   SM_Equip_Snowmobile_Lights      headlight + taillight: set Material = Neon in Studio
#
# Riding layout (for the Studio setup):
#   rider SITS astride the seat (seat top z = SEAT_TOP, rider hips around y = RIDER_Y), legs down both sides,
#   feet on the footboards (top z = BOARD_TOP), hands on the grips (GRIP_X, GRIP_Y, GRIP_Z).
import bpy, bmesh, math, os
from mathutils import Vector, Euler, Matrix

ROOT = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else \
    r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\Equipment\Equip_Snowmobile"
ITEM = "Snowmobile"
SEAT_TOP = 1.25
BOARD_TOP = 0.3          # lowered + widened 2026-11-10 after fitting the R15 rider pose in Studio
BOARD_X0, BOARD_X1 = 0.72, 2.07   # running boards reach this far out (feet splay out, shins clear the tunnel)
BOARD_Y0, BOARD_Y1 = -0.95, 1.45
RIDER_Y = 0.55
GRIP_X, GRIP_Y, GRIP_Z = 0.82, -0.85, 2.12

PAL = [(200, 30, 40), (238, 240, 246), (255, 205, 60), (25, 120, 60), (35, 37, 45),
       (58, 62, 74), (196, 206, 218), (95, 170, 230), (255, 240, 170), (255, 40, 40), (150, 92, 48)]
RED, WHITE, GOLD, GREEN, RUBBER, METAL, STEEL, ICE, LIGHT, TAIL, WOOD = range(len(PAL))


class Builder:
    def __init__(self, palette):
        self.pal = palette
        self.meshes = {}

    def _bm(self, obj):
        if obj not in self.meshes:
            bm = bmesh.new()
            bm.loops.layers.uv.new("UVMap")
            self.meshes[obj] = bm
        return self.meshes[obj]

    def _merge(self, obj, t, col):
        bm = self._bm(obj)
        uvl = bm.loops.layers.uv.active
        vm = {v: bm.verts.new(v.co) for v in t.verts}
        for f in t.faces:
            nf = bm.faces.new([vm[v] for v in f.verts])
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
        m = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
        bmesh.ops.transform(t, matrix=Matrix.Translation(Vector(c)) @ m, verts=t.verts)
        self._merge(obj, t, col)

    def profile(self, obj, pts_yz, x0, x1, col):
        """Side profile in the YZ plane (counter-clockwise seen from +X), extruded across x0..x1."""
        t = bmesh.new()
        a = [t.verts.new((x0, y, z)) for y, z in pts_yz]
        b = [t.verts.new((x1, y, z)) for y, z in pts_yz]
        t.faces.new(a)
        t.faces.new(list(reversed(b)))
        n = len(a)
        for i in range(n):
            t.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
        self._merge(obj, t, col)

    def cyl(self, obj, c, r, depth, col, axis='Z', r2=None, segs=10, rot=(0, 0, 0)):
        t = bmesh.new()
        bmesh.ops.create_cone(t, cap_ends=True, cap_tris=False, segments=segs, radius1=r,
                              radius2=r if r2 is None else r2, depth=depth)
        if axis == 'X':
            bmesh.ops.rotate(t, cent=Vector(), matrix=Matrix.Rotation(math.radians(90), 4, 'Y'), verts=t.verts)
        elif axis == 'Y':
            bmesh.ops.rotate(t, cent=Vector(), matrix=Matrix.Rotation(math.radians(90), 4, 'X'), verts=t.verts)
        m = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
        bmesh.ops.transform(t, matrix=Matrix.Translation(Vector(c)) @ m, verts=t.verts)
        self._merge(obj, t, col)

    def strut(self, obj, p0, p1, w, col):
        """Box from p0 to p1 with a square cross-section w."""
        p0, p1 = Vector(p0), Vector(p1)
        d = p1 - p0
        t = bmesh.new()
        bmesh.ops.create_cube(t, size=1.0)
        bmesh.ops.scale(t, vec=Vector((w, w, d.length)), verts=t.verts)
        rot = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix().to_4x4()
        bmesh.ops.transform(t, matrix=Matrix.Translation((p0 + p1) / 2) @ rot, verts=t.verts)
        self._merge(obj, t, col)


def build():
    b = Builder(PAL)
    O = "SM_Equip_Snowmobile"
    W = "SM_Equip_Snowmobile_Windshield"
    L = "SM_Equip_Snowmobile_Lights"

    # --- front steering skis (tips curl up at the front, -Y)
    for sx in (1, -1):
        x = 1.0 * sx
        b.profile(O, [(-1.25, 0.0), (-2.75, 0.0), (-3.05, 0.12), (-3.25, 0.4), (-3.18, 0.5),
                      (-2.98, 0.22), (-2.7, 0.1), (-1.25, 0.1)], x - 0.17, x + 0.17, STEEL)
        b.box(O, (x, -2.0, 0.11), (0.1, 1.3, 0.02), RED, bev=0)                   # ski stripe
        b.box(O, (x, -2.0, 0.22), (0.18, 0.5, 0.22), METAL, bev=0)               # spindle foot
        b.strut(O, (x, -2.0, 0.3), (0.62 * sx, -1.85, 0.78), 0.12, METAL)           # spindle
        b.strut(O, (0.62 * sx, -2.25, 0.62), (x * 0.92, -2.0, 0.32), 0.08, STEEL)   # A-arm front
        b.strut(O, (0.62 * sx, -1.55, 0.62), (x * 0.92, -2.0, 0.32), 0.08, STEEL)   # A-arm rear
        b.cyl(O, (0.72 * sx, -1.95, 0.9), 0.08, 0.5, GOLD, segs=6, rot=(15, 0, 0))  # shock spring

    # --- hood / cowl (red), side profile extruded across the width
    hood = [(-3.0, 0.62), (-0.85, 0.62), (-0.85, 1.38), (-1.15, 1.62), (-1.95, 1.5),
            (-2.65, 1.18), (-2.98, 0.88)]
    b.profile(O, hood, -0.86, 0.86, RED)
    b.profile(O, [(-3.05, 0.56), (-2.2, 0.56), (-2.2, 0.74), (-3.05, 0.74)], -0.92, 0.92, GOLD)  # front skid plate
    for sx in (1, -1):                                                                # candy-cane stripes
        for y, top in ((-2.4, 1.12), (-1.9, 1.3), (-1.4, 1.36)):                      # stay under the hood line
            h = top - 0.72
            b.box(O, (0.87 * sx, y, 0.72 + h / 2), (0.03, 0.18, h), WHITE, (30, 0, 0), 0)
        b.box(O, (0.875 * sx, -1.9, 0.68), (0.03, 2.1, 0.07), GOLD, bev=0)          # gold trim line
    b.box(O, (0, -1.55, 1.58), (1.3, 0.55, 0.05), WHITE, (-8, 0, 0), 0)           # hood top panel
    b.box(O, (0, -1.0, 1.42), (1.1, 0.35, 0.18), RUBBER, (-25, 0, 0), 0)          # dash
    b.box(O, (0, -3.06, 0.8), (1.5, 0.06, 0.08), GOLD, bev=0)                        # front bumper bar
    for sx in (1, -1):
        b.strut(O, (0.75 * sx, -3.06, 0.8), (0.75 * sx, -2.85, 0.62), 0.07, GOLD)

    # --- tunnel + seat
    b.box(O, (0, 0.85, 0.82), (1.5, 3.6, 0.46), RED, bev=0.05)                       # tunnel
    b.box(O, (0, 0.8, SEAT_TOP - 0.11), (1.05, 2.5, 0.22), GREEN, bev=0.07)          # seat cushion
    b.box(O, (0, 0.8, SEAT_TOP - 0.24), (1.12, 2.56, 0.06), WHITE, bev=0)         # seat piping
    b.box(O, (0, 2.1, SEAT_TOP + 0.04), (1.0, 0.25, 0.3), GREEN, (-15, 0, 0), 0.06)  # rear seat bump

    # --- handlebar
    b.strut(O, (0, -1.0, 1.5), (0, GRIP_Y, GRIP_Z - 0.06), 0.13, METAL)               # riser
    b.cyl(O, (0, GRIP_Y, GRIP_Z), 0.06, 2 * GRIP_X - 0.2, STEEL, axis='X', segs=8)   # bar
    for sx in (1, -1):
        b.cyl(O, (GRIP_X * sx, GRIP_Y, GRIP_Z), 0.085, 0.36, RUBBER, axis='X', segs=6)   # grips
        b.box(O, (GRIP_X * sx, GRIP_Y - 0.18, GRIP_Z + 0.05), (0.38, 0.06, 0.24), RED, (0, 0, 10 * sx), 0)  # guard

    # --- footboards (feet rest here)
    for sx in (1, -1):
        bx = (BOARD_X0 + BOARD_X1) / 2 * sx
        by = (BOARD_Y0 + BOARD_Y1) / 2
        bw, bl = BOARD_X1 - BOARD_X0, BOARD_Y1 - BOARD_Y0
        b.box(O, (bx, by, BOARD_TOP - 0.04), (bw, bl, 0.08), STEEL, bev=0)               # running board
        b.box(O, (BOARD_X1 * sx, by, BOARD_TOP + 0.03), (0.06, bl, 0.14), GOLD, bev=0)    # outer rail
        b.box(O, (bx, BOARD_Y0, BOARD_TOP + 0.03), (bw, 0.06, 0.14), GOLD, bev=0)         # front lip
        for y in (BOARD_Y0 + 0.3, BOARD_Y1 - 0.3):                                        # brackets to the tunnel
            b.strut(O, (BOARD_X0 * sx, y, BOARD_TOP - 0.06), (0.74 * sx, y, 0.66), 0.1, METAL)
            b.strut(O, ((BOARD_X0 + 0.6) * sx, y, BOARD_TOP - 0.08), (0.74 * sx, y, 0.62), 0.08, METAL)

    # --- rear track unit
    b.profile(O, [(-0.75, 0.25), (-0.55, 0.05), (2.4, 0.0), (2.7, 0.22), (2.55, 0.6), (-0.6, 0.62)],
              -0.62, 0.62, RUBBER)
    for i in range(9):                                                                # lugs under the track
        y = -0.35 + i * 0.33
        b.box(O, (0, y, 0.03), (1.26, 0.09, 0.06), METAL, bev=0)
    for sx in (1, -1):
        for y in (0.15, 1.05, 1.95):
            b.cyl(O, (0.66 * sx, y, 0.28), 0.22, 0.08, STEEL, axis='X', segs=8)       # bogie wheels
    b.box(O, (0, 2.7, 0.42), (1.3, 0.06, 0.6), RUBBER, (12, 0, 0), 0)              # snow flap

    # --- rear rack with a wrapped present
    for sx in (1, -1):
        b.box(O, (0.62 * sx, 2.45, 1.32), (0.06, 0.9, 0.06), GOLD, bev=0)
    b.box(O, (0, 2.9, 1.32), (1.3, 0.06, 0.06), GOLD, bev=0)
    b.box(O, (0, 2.45, 1.38), (0.75, 0.75, 0.08), WOOD, bev=0)                     # rack floor
    b.box(O, (0, 2.45, 1.75), (0.66, 0.66, 0.66), RED, bev=0.03)                      # present
    b.box(O, (0, 2.45, 1.75), (0.68, 0.14, 0.68), GOLD, bev=0)                        # ribbon
    b.box(O, (0, 2.45, 1.75), (0.14, 0.68, 0.68), GOLD, bev=0)
    for sx in (1, -1):                                                                # bow
        b.box(O, (0.14 * sx, 2.45, 2.14), (0.24, 0.1, 0.18), GOLD, (0, 35 * sx, 0), 0)

    # --- windshield (separate: glass in Studio)
    b.profile(W, [(-1.12, 1.62), (-1.0, 1.62), (-0.82, 2.25), (-0.94, 2.25)], -0.7, 0.7, ICE)

    # --- lights (separate: neon in Studio)
    b.box(L, (0, -2.99, 0.98), (0.55, 0.08, 0.2), LIGHT, (-35, 0, 0), 0)          # headlight
    for sx in (1, -1):
        b.box(L, (0.5 * sx, -2.8, 1.15), (0.22, 0.06, 0.12), LIGHT, (-50, 0, 0), 0)   # small side lights
    b.box(L, (0, 2.68, 0.95), (0.8, 0.05, 0.1), TAIL, bev=0)                       # taillight
    return b


def finish(b):
    os.makedirs(ROOT, exist_ok=True)
    sw = 8
    img = bpy.data.images.new("T_" + ITEM, len(b.pal) * sw, 8)
    px = []
    for _ in range(8):
        for x in range(len(b.pal) * sw):
            c = b.pal[x // sw]
            px += [c[0] / 255, c[1] / 255, c[2] / 255, 1.0]
    img.pixels = px
    img.filepath_raw = os.path.join(ROOT, "T_" + ITEM + ".png")
    img.file_format = 'PNG'
    img.save()
    mat = bpy.data.materials.new("M_" + ITEM)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tex = nt.nodes.new('ShaderNodeTexImage')
    tex.image = img
    tex.interpolation = 'Closest'
    nt.links.new(tex.outputs[0], bsdf.inputs[0])
    bsdf.inputs['Roughness'].default_value = 0.6
    col = bpy.data.collections.new("Equip_" + ITEM)
    bpy.context.scene.collection.children.link(col)
    main = "SM_Equip_" + ITEM
    minz = min(v.co.z for v in b.meshes[main].verts)
    objs, report, total = [], [], 0
    for name, bm in b.meshes.items():
        for v in bm.verts:
            v.co.z -= minz
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        me.materials.append(mat)
        ob = bpy.data.objects.new(name, me)
        col.objects.link(ob)
        objs.append(ob)
        tris = sum(len(p.vertices) - 2 for p in me.polygons)
        total += tris
        xs = [v.co.x for v in me.vertices]; ys = [v.co.y for v in me.vertices]; zs = [v.co.z for v in me.vertices]
        report.append("%s %d tris %.2f x %.2f x %.2f (y %.2f..%.2f)" % (name, tris, max(xs) - min(xs), max(ys) - min(ys),
                      max(zs) - min(zs), min(ys), max(ys)))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, main + ".blend"))
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.export_scene.fbx(filepath=os.path.join(ROOT, main + ".fbx"), use_selection=True,
                             axis_forward='-Z', axis_up='Y', apply_scale_options='FBX_SCALE_ALL',
                             object_types={'MESH'}, add_leaf_bones=False, path_mode='COPY', embed_textures=True)
    print("REPORT", " | ".join(report), "| TOTAL", total, "| z shift", round(minz, 3))
    return objs, mat


# ---------------------------------------------------------------- previews (not exported)
def proxy_rider(mat_col):
    """Rough default-R15 rider sitting astride (render only): checks seat / footboard / grip fit."""
    me_parts = []
    def part(name, c, s, rot=(0, 0, 0)):
        bpy.ops.mesh.primitive_cube_add(size=1, location=c, rotation=[math.radians(a) for a in rot])
        o = bpy.context.active_object
        o.scale = s
        o.name = "Proxy_" + name
        o.data.materials.append(mat_col)
        me_parts.append(o)
    seat = SEAT_TOP
    part("LowerTorso", (0, RIDER_Y, seat + 0.2), (2.0, 1.0, 0.4))
    part("UpperTorso", (0, RIDER_Y - 0.15, seat + 1.2), (2.0, 1.0, 1.6), (-8, 0, 0))
    part("Head", (0, RIDER_Y - 0.25, seat + 2.6), (1.2, 1.2, 1.2))
    for sx in (1, -1):
        # thighs forward-down to the knee, shins down to the footboard
        part("UpperLeg", (0.55 * sx, RIDER_Y - 0.55, seat + 0.0), (0.95, 1.2, 0.9), (-15, 0, 0))
        part("LowerLeg", (0.8 * sx, RIDER_Y - 1.05, BOARD_TOP + 0.45), (0.9, 0.95, 1.0), (20, 0, 0))
        part("Foot", (0.95 * sx, RIDER_Y - 1.15, BOARD_TOP + 0.15), (0.9, 1.0, 0.3))
        # arms from the shoulder to the grip
        sh = Vector((1.0 * sx, RIDER_Y - 0.25, seat + 1.85))
        grip = Vector((GRIP_X * sx, GRIP_Y, GRIP_Z))
        d = grip - sh
        bpy.ops.mesh.primitive_cube_add(size=1, location=(sh + grip) / 2)
        o = bpy.context.active_object
        o.scale = (0.8, 0.8, d.length)
        o.rotation_mode = 'QUATERNION'
        o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
        o.name = "Proxy_Arm"
        o.data.materials.append(mat_col)
        me_parts.append(o)
    return me_parts


def render_previews(objs):
    scene = bpy.context.scene
    try:
        scene.render.engine = 'BLENDER_WORKBENCH'
    except TypeError:
        pass
    sh = scene.display.shading
    sh.light = 'STUDIO'
    sh.color_type = 'TEXTURE'
    sh.show_shadows = True
    sh.show_cavity = True
    scene.render.resolution_x = 900
    scene.render.resolution_y = 600
    scene.render.film_transparent = True
    cam_data = bpy.data.cameras.new("Cam")
    cam_data.lens = 45
    cam = bpy.data.objects.new("Cam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    target = Vector((0, 0, 1.0))

    def shot(name, pos):
        cam.location = Vector(pos)
        cam.rotation_mode = 'QUATERNION'
        cam.rotation_quaternion = (target - cam.location).to_track_quat('-Z', 'Y')
        scene.render.filepath = os.path.join(ROOT, name)
        bpy.ops.render.render(write_still=True)

    shot("Render_Snowmobile.png", (-7.5, -9.0, 5.0))          # front three-quarter
    shot("Render_Snowmobile_Side.png", (-12.0, 0.0, 2.5))     # side
    shot("Render_Snowmobile_Rear.png", (6.5, 8.5, 5.5))       # rear three-quarter
    # rider fit check
    pm = bpy.data.materials.new("Proxy")
    pm.diffuse_color = (0.55, 0.75, 1.0, 1)
    sh.color_type = 'MATERIAL'
    for o in objs:
        o.active_material.diffuse_color = (0.85, 0.25, 0.25, 1)
    proxies = proxy_rider(pm)
    shot("Render_Snowmobile_RiderFit.png", (-12.0, 0.0, 3.5))
    shot("Render_Snowmobile_RiderFit34.png", (-8.0, -9.0, 6.0))
    for o in proxies:
        bpy.data.objects.remove(o)


bpy.ops.wm.read_homefile(use_empty=True)
objs, mat = finish(build())
render_previews(objs)
print("DONE")
