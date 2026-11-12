# Robux equipment "vehicles": Snowboard, Ski (+ Ski Pole) and Sled (with a turbo engine).
# Run in Blender with ITEM = "Snowboard" | "Ski" | "Sled" | None (all). Each item is built in an empty
# scene and saved/exported to its own folder Assets/Equip_<Item>/ (SM_Equip_<Item>.fbx/.blend + palette PNG).
# Low-poly boxes/profiles, one palette texture per item (colours survive the Studio import).
# Faces Blender -Y (forward in Studio). Origin at the bottom centre. 1 unit = 1 stud.
#
# Riding layout (for the Studio setup / animations later):
#   Snowboard: long axis = travel (Y). Rider stands SIDEWAYS (body turned 90 deg), feet on the two
#              bindings at y = -0.75 / +0.75, heel side +X (highbacks). Deck top at z = BOARD_TOP.
#   Ski:       one ski per foot (worn like the skates: *FootAttachment at the binding centre, sole at
#              z = SKI_SOLE). No poles.
#   Sled:      rider SITS on the deck (seat top z = SLED_SEAT), legs forward (-Y), back against the seat
#              back. Turbo engine behind the seat pushes it; SM_Equip_Sled_Flame is a separate mesh
#              (Neon in Studio, scale/flicker it when boosting).
import bpy, bmesh, math, os
from mathutils import Vector, Euler, Matrix

ROOT = r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets"
BOARD_TOP = 0.12
SKI_SOLE = 0.16
SLED_SEAT = 0.68

# ---------------------------------------------------------------- tiny build lib
class Builder:
    def __init__(self, palette):
        self.pal = palette
        self.meshes = {}  # object name -> bmesh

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
            bmesh.ops.bevel(t, geom=list(t.verts) + list(t.edges), offset=min(b, min(s) * 0.45), segments=1, affect='EDGES', profile=0.5)
        m = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix().to_4x4()
        bmesh.ops.transform(t, matrix=Matrix.Translation(Vector(c)) @ m, verts=t.verts)
        self._merge(obj, t, col)

    def profile(self, obj, pts_yz, x0, x1, col):
        """Side profile in the YZ plane (counter-clockwise), extruded across x0..x1."""
        t = bmesh.new()
        a = [t.verts.new((x0, y, z)) for y, z in pts_yz]
        b = [t.verts.new((x1, y, z)) for y, z in pts_yz]
        t.faces.new(a)
        t.faces.new(list(reversed(b)))
        n = len(a)
        for i in range(n):
            t.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
        self._merge(obj, t, col)

    def cyl(self, obj, c, r, depth, col, axis='Z', r2=None, segs=12, rot=(0, 0, 0)):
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

    def finish(self, item, ground=True):
        folder = os.path.join(ROOT, "Equip_" + item)
        os.makedirs(folder, exist_ok=True)
        # palette
        sw = 8
        img = bpy.data.images.new("T_" + item, len(self.pal) * sw, 8)
        px = []
        for _ in range(8):
            for x in range(len(self.pal) * sw):
                c = self.pal[x // sw]
                px += [c[0] / 255, c[1] / 255, c[2] / 255, 1.0]
        img.pixels = px
        img.filepath_raw = os.path.join(folder, "T_" + item + ".png")
        img.file_format = 'PNG'
        img.save()
        mat = bpy.data.materials.new("M_" + item)
        mat.use_nodes = True
        nt = mat.node_tree
        bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
        tex = nt.nodes.new('ShaderNodeTexImage')
        tex.image = img
        tex.interpolation = 'Closest'
        nt.links.new(tex.outputs[0], bsdf.inputs[0])
        bsdf.inputs['Roughness'].default_value = 0.6
        col = bpy.data.collections.new("Equip_" + item)
        bpy.context.scene.collection.children.link(col)
        # ground: lowest vertex of the MAIN object at z = 0 (all objects shifted together)
        main = "SM_Equip_" + item
        minz = min(v.co.z for v in self.meshes[main].verts) if ground else 0.0
        objs, report = [], []
        for name, bm in self.meshes.items():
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
            xs = [v.co.x for v in me.vertices]; ys = [v.co.y for v in me.vertices]; zs = [v.co.z for v in me.vertices]
            report.append("%s %d tris %.2f x %.2f x %.2f" % (name, sum(len(p.vertices) - 2 for p in me.polygons),
                          max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs)))
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(folder, main + ".blend"))
        win = bpy.context.window_manager.windows[0]
        with bpy.context.temp_override(window=win, selected_objects=objs, active_object=objs[0]):
            bpy.ops.export_scene.fbx(filepath=os.path.join(folder, main + ".fbx"), use_selection=True,
                                     axis_forward='-Z', axis_up='Y', apply_scale_options='FBX_SCALE_ALL',
                                     object_types={'MESH'}, add_leaf_bones=False, path_mode='COPY', embed_textures=True)
        print(item, "|", " | ".join(report), "| z shift", round(minz, 3))


# ---------------------------------------------------------------- Snowboard
def build_snowboard():
    PAL = [(200, 30, 40), (238, 240, 246), (95, 170, 230), (45, 50, 62), (25, 27, 34), (196, 206, 218)]
    DECK, WHITE, ICE, BIND, STRAP, STEEL = range(6)
    b = Builder(PAL)
    O = "SM_Equip_Snowboard"
    # deck with an upturned nose (-Y) and tail (+Y)
    top, L = BOARD_TOP, 2.2
    b.profile(O, [(L, 0.3), (L - 0.3, 0.06), (L - 0.6, 0.0), (-L + 0.6, 0.0), (-L + 0.3, 0.06), (-L, 0.3),
                  (-L, 0.3 + top), (-L + 0.3, 0.06 + top), (-L + 0.6, top), (L - 0.6, top), (L - 0.3, 0.06 + top), (L, 0.3 + top)],
              -0.62, 0.62, DECK)
    b.profile(O, [(L, 0.3), (L - 0.3, 0.06), (L - 0.6, 0.0), (-L + 0.6, 0.0), (-L + 0.3, 0.06), (-L, 0.3),
                  (-L, 0.33), (-L + 0.3, 0.09), (-L + 0.6, 0.03), (L - 0.6, 0.03), (L - 0.3, 0.09), (L, 0.33)],
              -0.64, 0.64, STEEL)                                                   # steel edge strip
    for y in (-1.25, 0.0, 1.25):                                                    # white candy stripes
        b.box(O, (0, y, top + 0.01), (1.2, 0.22, 0.02), WHITE, (0, 0, 30), 0)
    b.box(O, (0, -1.85, top + 0.12), (0.9, 0.25, 0.02), ICE, (-40, 0, 0), 0)        # nose logo bar
    # bindings (feet across the board, heel side +X)
    for y in (-0.75, 0.75):
        b.box(O, (0, y, top + 0.05), (0.9, 0.62, 0.1), BIND, (0, 0, 12 if y < 0 else -12), 0.03)
        b.box(O, (0.42, y, top + 0.38), (0.12, 0.58, 0.6), BIND, (0, -12, 0), 0.04)    # highback
        for dy in (-0.16, 0.18):
            b.box(O, (0, y + dy, top + 0.3), (0.82, 0.14, 0.1), STRAP, (0, 0, 0), 0.03)
    b.finish("Snowboard")


# ---------------------------------------------------------------- Ski (+ pole)
def build_ski():
    PAL = [(55, 140, 220), (238, 240, 246), (200, 30, 40), (45, 50, 62), (196, 206, 218), (25, 27, 34)]
    SKI, WHITE, RED, BIND, STEEL, BLACK = range(6)
    b = Builder(PAL)
    O = "SM_Equip_Ski"
    # one ski: tip curls up at the front (-Y)
    b.profile(O, [(2.1, 0.0), (-1.6, 0.0), (-1.95, 0.08), (-2.2, 0.3), (-2.25, 0.42), (-2.15, 0.44),
                  (-1.95, 0.2), (-1.6, 0.1), (2.1, 0.1)], -0.18, 0.18, SKI)
    b.box(O, (0, 0.6, 0.11), (0.12, 2.6, 0.02), WHITE, bev=0)                        # stripe
    b.box(O, (0, -2.12, 0.33), (0.38, 0.08, 0.12), RED, (-60, 0, 0), 0.02)            # red tip cap
    b.box(O, (0, 0.0, 0.13), (0.3, 1.25, 0.05), BIND, bev=0.01)                       # binding plate
    b.box(O, (0, -0.5, 0.2), (0.34, 0.26, 0.14), BIND, bev=0.04)                      # toe piece
    b.box(O, (0, 0.52, 0.22), (0.34, 0.3, 0.18), BIND, bev=0.04)                      # heel piece
    b.box(O, (0, 0.52, 0.32), (0.2, 0.2, 0.05), RED, bev=0.02)                        # heel lever
    # no poles (user, 2026-11-09)
    b.finish("Ski")


# ---------------------------------------------------------------- Sled with turbo
def build_sled():
    PAL = [(200, 30, 40), (150, 92, 48), (196, 206, 218), (255, 205, 60), (58, 62, 74),
           (95, 170, 230), (255, 140, 30), (255, 235, 120), (238, 240, 246)]
    RED, WOOD, STEEL, GOLD, METAL, ICE, FLAME, FLAMEIN, WHITE = range(9)
    b = Builder(PAL)
    O = "SM_Equip_Sled"
    # steel runners with curled fronts
    for sx in (1, -1):
        b.profile(O, [(2.2, 0.0), (-1.75, 0.0), (-2.15, 0.22), (-2.32, 0.62), (-2.2, 0.98), (-2.02, 0.92),
                      (-2.12, 0.62), (-1.98, 0.3), (-1.7, 0.14), (2.2, 0.14)], 0.95 * sx - 0.07, 0.95 * sx + 0.07, STEEL)
        for y in (-1.4, -0.2, 1.0, 1.95):                                             # posts
            b.box(O, (0.95 * sx, y, 0.33), (0.12, 0.16, 0.4), STEEL, bev=0.02)
        b.box(O, (1.04 * sx, 0.2, 0.86), (0.1, 3.5, 0.22), RED, bev=0.04)             # side rails
    # wooden slat deck
    for x in (-0.8, -0.4, 0.0, 0.4, 0.8):
        b.box(O, (x, 0.1, 0.6), (0.34, 4.1, 0.1), WOOD, bev=0.03)
    for y in (-1.45, 1.6):
        b.box(O, (0, y, 0.5), (2.12, 0.22, 0.1), RED, bev=0.03)                       # cross bars
    b.box(O, (0, -1.98, 0.78), (2.0, 0.18, 0.38), RED, (20, 0, 0), 0.05)              # front bumper
    b.box(O, (0, -2.0, 0.98), (1.7, 0.06, 0.06), GOLD, (20, 0, 0), 0)
    # seat back + cushion
    b.box(O, (0, 1.95, 1.05), (2.0, 0.24, 0.8), RED, (-10, 0, 0), 0.06)
    b.box(O, (0, 1.85, 1.45), (2.04, 0.3, 0.08), GOLD, (-10, 0, 0), 0.02)
    b.box(O, (0, 0.95, 0.68), (1.8, 1.7, 0.06), WHITE, bev=0.02)                      # seat cushion
    # turbo engine behind the seat
    ey, ez = 2.75, 1.0
    b.box(O, (0, 2.25, 0.85), (0.5, 0.6, 0.45), METAL, bev=0.05)                      # mount
    b.cyl(O, (0, ey, ez), 0.45, 1.1, METAL, axis='Y', segs=12)                        # body
    b.cyl(O, (0, ey - 0.5, ez), 0.5, 0.1, ICE, axis='Y', segs=12)                     # rings
    b.cyl(O, (0, ey + 0.25, ez), 0.5, 0.1, ICE, axis='Y', segs=12)
    b.cyl(O, (0, ey - 0.62, ez), 0.3, 0.2, METAL, axis='Y', r2=0.45, segs=12)         # intake cone
    b.cyl(O, (0, ey + 0.72, ez), 0.45, 0.35, METAL, axis='Y', r2=0.32, segs=12)       # nozzle
    b.cyl(O, (0, ey + 0.9, ez), 0.32, 0.04, GOLD, axis='Y', segs=12)                  # nozzle lip
    b.profile(O, [(ey + 0.55, ez + 0.38), (ey - 0.2, ez + 0.38), (ey + 0.3, ez + 0.85), (ey + 0.62, ez + 0.85)],
              -0.05, 0.05, RED)                                                       # top fin
    for sx in (1, -1):                                                                # side fins
        b.box(O, (0.55 * sx, ey + 0.3, ez - 0.15), (0.3, 0.55, 0.08), RED, (0, 25 * sx, 0), 0.02)
    # flame (separate mesh, points backwards +Y)
    F = "SM_Equip_Sled_Flame"
    b.cyl(F, (0, ey + 1.35, ez), 0.3, 0.9, FLAME, axis='Y', r2=0.0, segs=10)
    b.cyl(F, (0, ey + 1.2, ez), 0.18, 0.55, FLAMEIN, axis='Y', r2=0.0, segs=8)
    b.finish("Sled")


BUILDERS = {"Snowboard": build_snowboard, "Ski": build_ski, "Sled": build_sled}
for name in ([ITEM] if globals().get("ITEM") else list(BUILDERS)):
    bpy.ops.wm.read_homefile(use_empty=True)
    BUILDERS[name]()
