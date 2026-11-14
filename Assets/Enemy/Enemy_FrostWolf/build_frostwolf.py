# Frost Wolf enemy (Steal a Present!, 2026-11-14). One wolf of the Frost Wolf Pack (clone it 3-4x in Studio and
# run them as a squad like the Penguin Squad). Icy blue-white fur, ice spikes along the back, glowing cyan eyes,
# bared fangs. Four legs on the R15 names (gear_lib.quad_bones). Extra bones: Jaw, EyeGlow, Tail1, Tail2.
# Run: blender --background --factory-startup --python build_frostwolf.py
import sys, os
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy
import gear_lib as G

NAME = "FrostWolf"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(206, 222, 238), (150, 176, 206), (90, 120, 160), (120, 220, 255), (240, 248, 255), (30, 34, 46),
       (170, 60, 80)]
FUR, FURD, FURDD, ICE, WHITE, BLACK, MOUTH = range(len(PAL))
BZ = 2.2
FY, BY = -1.2, 1.4
LX = 0.6

BONES = G.quad_bones(BZ, FY, BY, LX, 1.05, 0.32, -1.5, -2.9, 3.0, extra=[
    ('Jaw', 'Head', (0, -2.35, 2.55), (0, -3.25, 2.45)),
    ('EyeGlow', 'Head', (0, -2.6, 3.2), (0, -2.9, 3.2)),
    ('Tail1', 'LowerTorso', (0, 2.0, 2.5), (0, 2.8, 2.3)),
    ('Tail2', 'Tail1', (0, 2.8, 2.3), (0, 3.5, 1.9)),
])


def build():
    b = G.Builder(PAL)
    B = b.box
    B('LowerTorso', (0, 0.8, BZ), (1.35, 2.4, 1.2), FUR, bev=0.25)
    B('UpperTorso', (0, -0.8, BZ + 0.1), (1.5, 1.6, 1.45), FUR, bev=0.3)
    B('UpperTorso', (0, -1.45, BZ - 0.15), (1.1, 0.5, 1.0), WHITE, bev=0.2)          # chest ruff
    B('LowerTorso', (0, 0.6, BZ - 0.55), (1.0, 2.0, 0.2), WHITE, bev=0.08)           # belly
    for i, (y, h) in enumerate(((-1.2, 0.6), (-0.6, 0.75), (0.0, 0.65), (0.6, 0.55), (1.2, 0.45))):  # ice spikes
        bone = 'UpperTorso' if y < -0.3 else 'LowerTorso'
        b.cyl(bone, (0, y, BZ + 0.65 + h / 2), 0.17, h, ICE, r2=0.02, segs=6, rot=(15, 0, 0))
    # head
    B('Head', (0, -2.15, 3.05), (1.15, 1.1, 1.0), FUR, bev=0.22)
    B('Head', (0, -2.85, 2.8), (0.6, 0.9, 0.42), FURD, bev=0.1)                       # snout
    B('Head', (0, -3.3, 2.92), (0.25, 0.12, 0.18), BLACK, bev=0.04)                   # nose
    for sx in (1, -1):
        b.profile('Head', [(-0.25, 0), (0.25, 0), (0.05, 0.75)], -0.07, 0.07, FUR, center=(0.4 * sx, -2.0, 3.45))
        B('Head', (0.4 * sx, -2.08, 3.7), (0.08, 0.04, 0.35), FURDD, bev=0)
        B('EyeGlow', (0.3 * sx, -2.7, 3.2), (0.3, 0.08, 0.16), ICE, (0, 0, 12 * sx), 0.03)
        B('Head', (0.3 * sx, -2.72, 3.36), (0.36, 0.1, 0.08), FURDD, (0, -22 * sx, 0), 0)   # brow
        B('Head', (0.18 * sx, -3.05, 2.55), (0.08, 0.08, 0.2), WHITE, bev=0)             # upper fangs
    B('Jaw', (0, -2.85, 2.48), (0.5, 0.8, 0.22), FURD, bev=0.06)
    B('Jaw', (0, -2.8, 2.6), (0.38, 0.6, 0.04), MOUTH, bev=0)
    for sx in (1, -1):
        B('Jaw', (0.16 * sx, -3.15, 2.66), (0.07, 0.07, 0.16), WHITE, bev=0)
    # tail (bushy, frosted tip)
    B('Tail1', (0, 2.4, 2.4), (0.45, 1.0, 0.45), FUR, (12, 0, 0), 0.12)
    B('Tail2', (0, 3.15, 2.1), (0.5, 0.9, 0.5), FUR, (25, 0, 0), 0.14)
    B('Tail2', (0, 3.55, 1.88), (0.4, 0.3, 0.4), ICE, (25, 0, 0), 0.1)
    # legs
    for side, sx in (('Left', 1), ('Right', -1)):
        x = LX * sx
        for up, lo, ft, y in (('UpperArm', 'LowerArm', 'Hand', FY), ('UpperLeg', 'LowerLeg', 'Foot', BY)):
            B(side + up, (x, y, 1.55), (0.5, 0.65, 1.0), FUR, bev=0.12)
            B(side + lo, (x, y + (0.08 if up == 'UpperLeg' else 0), 0.68), (0.36, 0.4, 0.8), FURD, bev=0.08)
            B(side + ft, (x, y - 0.12, 0.14), (0.45, 0.6, 0.28), FURD, bev=0.07)
            B(side + lo, (x, y, 0.95), (0.42, 0.46, 0.14), ICE, bev=0.03)                 # ice band
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
arm, meshes = G.build_rig(NAME, BONES, b, PAL, FOLDER)
G.finish_rig(NAME, arm, meshes, FOLDER, {"EyeGlow": "Neon", "rig": "quadruped on R15 names",
                                         "pack": "clone 3-4x in Studio, squad like the Penguin Squad"})
# render the pack: 2 extra copies (render only, after the export)
extra = []
for dx, dy in ((2.6, 4.2), (-2.6, 4.6)):
    for o in meshes:
        c = o.copy()
        c.modifiers.clear()
        c.parent = None
        c.location = (dx, dy, 0)
        bpy.context.scene.collection.objects.link(c)
        extra.append(c)
G.shop_render(meshes + extra, os.path.join(G.RENDERS, "Enemies", "Render_" + NAME + "Pack.png"))
for o in extra:
    o.hide_render = True
G.shop_render(meshes, os.path.join(G.RENDERS, "Enemies", "Render_" + NAME + ".png"))
print("DONE")
