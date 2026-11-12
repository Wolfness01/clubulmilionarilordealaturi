# SM_Toy_Ancient_ButterSquishy: squishy toy stick of butter in a yellow paper wrapper with navy
# "SALTED BUTTER / 4OZ. / NET WT. (113 G)" print (toy #92, Ancient). Rebuilt 2026-11-09 from the user's
# reference photo (the earlier dish + knife version was rejected). Uses Assets/_Shared/toy_lib.py.
# Long axis along X, printed side faces Blender -Y (forward in Studio).
# Yellow is close to the Gold mutation: give the model a GoldColor override in Studio (like the Rubber Duck).
NAME = "SM_Toy_Ancient_ButterSquishy"
COLLECTION = "Toy_ButterSquishy"
COLORS = {
    "Wrapper": (245, 205, 20),   # butter-yellow paper wrapper
    "Fold":    (225, 178, 10),   # end folds + top seam, a shade darker so they read
    "Print":   (25, 45, 100),    # navy print
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

L, D, H = 3.6, 1.35, 1.5          # stick length (X), depth (Y), height (Z): chunky squishy proportions
FY = -D / 2                       # front face

# wrapped stick, soft 1-segment bevel
box("Wrapper", (0, 0, H / 2), (L, D, H), bev=0.14)

# paper seam along the top back edge
box("Fold", (0, D / 2 - 0.2, H + 0.005), (L - 0.3, 0.3, 0.03), bev=0)

# folded ends: a top and bottom triangle flap plus a side flap on each end
for sx in (1, -1):
    x0 = sx * (L / 2 - 0.01)
    x1 = sx * (L / 2 + 0.03)
    lo, hi = (x0, x1) if sx > 0 else (x1, x0)
    i = 0.2                                                                                  # stay inside the bevel
    prism("Fold", [(-D / 2 + i, H - i), (D / 2 - i, H - i), (0, H * 0.52)], lo, hi)          # top flap
    prism("Fold", [(-D / 2 + i, i), (0, H * 0.4), (D / 2 - i, i)], lo, hi)                   # bottom flap


def text(part, s, font, cx, cz, w, h, depth=0.05):
    """Text mesh fitted to w x h studs, centred at (cx, cz) on the front face, facing -Y."""
    cu = bpy.data.curves.new("tmp_txt", 'FONT')
    cu.body = s
    cu.font = bpy.data.fonts.load(font, check_existing=True)
    cu.extrude = depth / 2
    cu.resolution_u = 2
    cu.fill_mode = 'BOTH'
    ob = bpy.data.objects.new("tmp_txt", cu)
    bpy.context.scene.collection.objects.link(ob)
    dg = bpy.context.evaluated_depsgraph_get()
    me = ob.evaluated_get(dg).to_mesh()
    t = bmesh.new()
    t.from_mesh(me)
    ob.evaluated_get(dg).to_mesh_clear()
    bpy.data.objects.remove(ob, do_unlink=True)
    bpy.data.curves.remove(cu)
    bmesh.ops.remove_doubles(t, verts=t.verts, dist=1e-4)
    xs = [v.co.x for v in t.verts]; ys = [v.co.y for v in t.verts]
    mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    sx_, sy_ = w / (max(xs) - min(xs)), h / (max(ys) - min(ys))
    for v in t.verts:
        x, y, z = (v.co.x - mx) * sx_, (v.co.y - my) * sy_, v.co.z
        v.co = Vector((cx + x, FY - z, cz + y))     # XY text plane -> XZ, normal +Z -> -Y
    _merge(part, t)


IMPACT = r"C:\Windows\Fonts\impact.ttf"
ARIALBD = r"C:\Windows\Fonts\arialbd.ttf"
text("Print", "BUTTER", IMPACT, 0.62, 0.62, 1.55, 0.46)
text("Print", "SALTED", ARIALBD, 0.62, 0.99, 0.5, 0.11)
text("Print", "4OZ.", IMPACT, -0.75, 0.68, 0.66, 0.34)
text("Print", "NET WT. (113 G)", ARIALBD, -0.75, 0.38, 1.1, 0.11)
finalize()
