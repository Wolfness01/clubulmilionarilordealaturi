# Yule Cat enemy (Steal a Present!, 2026-11-14). Giant black cat from Icelandic Christmas folklore: glowing
# yellow eyes, red collar with a gold bell, fluffy chest, curled tail. Four legs on the R15 names (see
# gear_lib.quad_bones): arms = front legs, legs = back legs. Extra bones: Jaw (+X rotation opens), EyeGlow
# (Neon in Studio), Tail1 / Tail2. Faces Blender -Y.
# Run: blender --background --factory-startup --python build_yulecat.py
import sys, os
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy
import gear_lib as G

NAME = "YuleCat"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(34, 32, 40), (58, 56, 68), (255, 214, 40), (200, 30, 40), (255, 205, 60), (238, 236, 240),
       (255, 140, 160), (20, 18, 24)]
FUR, FURL, EYE, RED, GOLD, WHITE, PINK, BLACK = range(len(PAL))
BZ = 3.1          # body height
FY, BY = -1.7, 1.9
LX = 0.95

BONES = G.quad_bones(BZ, FY, BY, LX, 1.45, 0.42, -2.0, -3.5, 4.7, extra=[
    ('Jaw', 'Head', (0, -2.95, 4.1), (0, -3.85, 4.0)),
    ('EyeGlow', 'Head', (0, -3.6, 4.75), (0, -3.9, 4.75)),
    ('Tail1', 'LowerTorso', (0, 2.7, 3.5), (0, 3.5, 4.4)),
    ('Tail2', 'Tail1', (0, 3.5, 4.4), (0, 3.3, 5.8)),
])


def build():
    b = G.Builder(PAL)
    B = b.box
    # rear body + chest
    B('LowerTorso', (0, 1.2, BZ), (2.1, 3.2, 2.0), FUR, bev=0.4)
    B('UpperTorso', (0, -1.1, BZ + 0.15), (2.3, 2.2, 2.2), FUR, bev=0.45)
    B('UpperTorso', (0, -2.05, BZ - 0.1), (1.5, 0.5, 1.5), FURL, bev=0.25)          # fluffy chest
    B('UpperTorso', (0, -1.95, BZ + 0.95), (2.0, 0.7, 0.3), RED, (25, 0, 0), 0.06)   # collar
    b.ball('UpperTorso', (0, -2.35, BZ + 0.45), 0.3, GOLD, segs=8, rings=6)          # bell
    B('UpperTorso', (0, -2.62, BZ + 0.4), (0.1, 0.06, 0.18), BLACK, bev=0)
    # head
    B('Head', (0, -3.1, 4.75), (1.9, 1.6, 1.5), FUR, bev=0.35)
    B('Head', (0, -3.85, 4.45), (0.95, 0.4, 0.55), FURL, bev=0.15)                  # muzzle
    B('Head', (0, -4.08, 4.62), (0.3, 0.1, 0.2), PINK, bev=0.04)                    # nose
    for sx in (1, -1):
        b.profile('Head', [(-0.4, 0), (0.4, 0), (0.05, 0.85)], -0.08, 0.08, FUR, rot=(0, 0, 0),
                  center=(0.65 * sx, -2.9, 5.35))                                     # ears
        B('Head', (0.65 * sx, -3.0, 5.62), (0.1, 0.05, 0.35), PINK, bev=0)
        B('Head', (0.55 * sx, -3.9, 4.35), (0.6, 0.04, 0.03), WHITE, (0, 0, 15 * sx), 0)   # whiskers
        B('Head', (0.55 * sx, -3.9, 4.5), (0.6, 0.04, 0.03), WHITE, (0, 0, -10 * sx), 0)
        B('EyeGlow', (0.45 * sx, -3.88, 4.95), (0.45, 0.1, 0.32), EYE, bev=0.05)       # glowing eyes
        B('Head', (0.45 * sx, -3.94, 4.95), (0.1, 0.04, 0.3), BLACK, bev=0)          # slit pupils
        B('Head', (0.45 * sx, -3.88, 5.22), (0.55, 0.12, 0.12), BLACK, (0, -20 * sx, 0), 0)  # angry brows
    B('Jaw', (0, -3.6, 4.05), (0.85, 0.75, 0.3), FUR, bev=0.08)
    for sx in (1, -1):
        B('Jaw', (0.22 * sx, -3.9, 4.25), (0.1, 0.1, 0.2), WHITE, bev=0)              # fangs
        B('Head', (0.25 * sx, -4.0, 4.18), (0.1, 0.1, 0.22), WHITE, bev=0)
    # tail
    B('Tail1', (0, 3.1, 3.95), (0.55, 0.55, 1.4), FUR, (-40, 0, 0), 0.15)
    B('Tail2', (0, 3.4, 5.1), (0.5, 0.5, 1.5), FUR, (10, 0, 0), 0.15)
    B('Tail2', (0, 3.3, 5.85), (0.55, 0.55, 0.3), FURL, bev=0.1)
    # legs
    for side, sx in (('Left', 1), ('Right', -1)):
        x = LX * sx
        for up, lo, ft, y in (('UpperArm', 'LowerArm', 'Hand', FY), ('UpperLeg', 'LowerLeg', 'Foot', BY)):
            B(side + up, (x, y, 2.2), (0.85, 1.0, 1.4), FUR, bev=0.2)
            B(side + lo, (x, y, 0.95), (0.65, 0.75, 1.1), FUR, bev=0.15)
            B(side + ft, (x, y - 0.15, 0.2), (0.8, 1.0, 0.4), FUR, bev=0.12)
            for dx in (-0.22, 0, 0.22):
                B(side + ft, (x + dx, y - 0.68, 0.12), (0.12, 0.14, 0.12), WHITE, bev=0)     # claws
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
arm, meshes = G.build_rig(NAME, BONES, b, PAL, FOLDER)
G.finish_rig(NAME, arm, meshes, FOLDER, {"EyeGlow": "Neon", "rig": "quadruped on R15 names"})
G.shop_render(meshes, os.path.join(G.RENDERS, "Enemies", "Render_" + NAME + ".png"))
print("DONE")
