# Ornament Spider enemy (Steal a Present!, 2026-11-14). A spider made of Christmas baubles: shiny red ornament
# abdomen with a gold cap and hook, green bauble body, six glowing eyes, fangs, eight tinsel legs.
# Rig on R15 names: LowerTorso = abdomen, UpperTorso = body, Head; the 8 legs ride on the 4 limb chains
# (Left/Right UpperArm-LowerArm-Hand = the 2 front legs of that side, UpperLeg-LowerLeg-Foot = the 2 back legs).
# Extra bones: Jaw (fangs), EyeGlow (Neon in Studio). Faces Blender -Y.
# Run: blender --background --factory-startup --python build_ornamentspider.py
import sys, os
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy
import gear_lib as G

NAME = "OrnamentSpider"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(200, 24, 36), (240, 90, 100), (25, 130, 60), (255, 205, 60), (196, 206, 218), (30, 28, 34),
       (120, 255, 160), (238, 240, 246)]
RED, REDL, GREEN, GOLD, SILVER, BLACK, EYE, WHITE = range(len(PAL))
BZ = 2.6
# legs: (chain, y at the body, knee, foot) per side; two legs per chain
LEGS = {
    'Arm': [(-0.85, (2.2, -2.2, 3.7), (3.3, -3.4, 0.0)), (-0.35, (2.5, -0.9, 3.9), (3.8, -1.3, 0.0))],
    'Leg': [(0.15, (2.5, 0.5, 3.9), (3.8, 0.9, 0.0)), (0.6, (2.2, 1.7, 3.7), (3.3, 2.9, 0.0))],
}


def leg_avg(chain):
    l = LEGS[chain]
    a = lambda i, j: (l[0][i][j] + l[1][i][j]) / 2
    return (0.7, (l[0][0] + l[1][0]) / 2, BZ), (a(1, 0), a(1, 1), a(1, 2)), (a(2, 0), a(2, 1), 1.2)


BONES = [
    ('Root', None, (0, 0, 0), (0, 0, 0.6)),
    ('HumanoidRootNode', 'Root', (0, 0, BZ), (0, 0, BZ + 0.6)),
    ('LowerTorso', 'HumanoidRootNode', (0, 0.2, BZ), (0, 2.4, BZ + 0.6)),
    ('UpperTorso', 'LowerTorso', (0, 0.2, BZ), (0, -1.0, BZ)),
    ('Head', 'UpperTorso', (0, -1.0, BZ), (0, -1.9, BZ + 0.2)),
    ('Jaw', 'Head', (0, -1.75, BZ - 0.2), (0, -2.1, BZ - 0.7)),
    ('EyeGlow', 'Head', (0, -1.9, BZ + 0.4), (0, -2.2, BZ + 0.4)),
]
for side, sx in (('Left', 1), ('Right', -1)):
    for chain, (up, lo, ft) in (('Arm', ('UpperArm', 'LowerArm', 'Hand')), ('Leg', ('UpperLeg', 'LowerLeg', 'Foot'))):
        hip, knee, ankle = leg_avg(chain)
        par = 'UpperTorso' if chain == 'Arm' else 'LowerTorso'
        f = lambda p: (p[0] * sx, p[1], p[2])
        BONES += [(side + up, par, f(hip), f(knee)), (side + lo, side + up, f(knee), f(ankle)),
                  (side + ft, side + lo, f(ankle), (ankle[0] * sx * 1.05, ankle[1], 0.02))]


def build():
    b = G.Builder(PAL)
    # abdomen = big red ornament with gold cap + hook
    b.ball('LowerTorso', (0, 1.55, BZ + 0.55), 1.55, RED, segs=14, rings=9)
    b.cyl('LowerTorso', (0, 1.55, BZ + 0.55), 1.575, 0.16, GOLD, segs=14)                          # gold band
    b.cyl('LowerTorso', (0, 1.55, BZ + 0.95), 1.47, 0.1, WHITE, segs=14)
    b.cyl('LowerTorso', (0, 1.55, BZ + 0.15), 1.47, 0.1, WHITE, segs=14)
    b.ball('LowerTorso', (0.55, 0.65, BZ + 1.35), 0.32, REDL, segs=8, rings=5, scale=(1, 0.6, 1))   # shine
    b.cyl('LowerTorso', (0, 2.95, BZ + 0.95), 0.42, 0.45, GOLD, axis='Y', segs=10, rot=(-25, 0, 0))  # cap
    b.tube('LowerTorso', (0, 3.25, BZ + 1.15), (0, 3.5, BZ + 1.55), 0.06, SILVER)                     # hook
    b.tube('LowerTorso', (0, 3.5, BZ + 1.55), (0, 3.25, BZ + 1.85), 0.06, SILVER)
    # body = green bauble
    b.ball('UpperTorso', (0, -0.55, BZ), 0.85, GREEN, segs=12, rings=8)
    b.cyl('UpperTorso', (0, -0.55, BZ), 0.87, 0.12, GOLD, segs=12)
    # head + 6 eyes + fangs
    b.ball('Head', (0, -1.55, BZ + 0.1), 0.62, RED, segs=10, rings=7)
    for x, z, r in ((0.22, 0.42, 0.13), (-0.22, 0.42, 0.13), (0.42, 0.25, 0.09), (-0.42, 0.25, 0.09),
                    (0.12, 0.62, 0.07), (-0.12, 0.62, 0.07)):
        b.ball('EyeGlow', (x, -2.08, BZ + z), r, EYE, segs=8, rings=5)
    for sx in (1, -1):
        b.cyl('Jaw', (0.18 * sx, -2.0, BZ - 0.45), 0.09, 0.5, WHITE, r2=0.02, segs=6, rot=(15, 0, 0))
        b.box('Jaw', (0.18 * sx, -1.92, BZ - 0.18), (0.18, 0.18, 0.12), BLACK, bev=0.03)
    # tinsel legs (gold + silver segments, a bauble at each knee)
    for side, sx in (('Left', 1), ('Right', -1)):
        for chain, (up, lo, ft) in (('Arm', ('UpperArm', 'LowerArm', 'Hand')), ('Leg', ('UpperLeg', 'LowerLeg', 'Foot'))):
            for i, (y0, knee, foot) in enumerate(LEGS[chain]):
                hip = (0.55 * sx, y0, BZ)
                kn = (knee[0] * sx, knee[1], knee[2])
                ankle = (kn[0] + (foot[0] * sx - kn[0]) * 0.7, kn[1] + (foot[1] - kn[1]) * 0.7, 1.2)
                tip = (foot[0] * sx, foot[1], 0.02)
                col = GOLD if i == 0 else SILVER
                b.tube(side + up, hip, kn, 0.13, col, segs=6)
                b.ball(side + up, kn, 0.2, RED if i == 0 else GREEN, segs=8, rings=5)
                b.tube(side + lo, kn, ankle, 0.1, col, segs=6)
                b.tube(side + ft, ankle, tip, 0.08, col, segs=6, r2=0.03)
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
arm, meshes = G.build_rig(NAME, BONES, b, PAL, FOLDER)
G.finish_rig(NAME, arm, meshes, FOLDER, {"EyeGlow": "Neon (6 eyes)",
                                         "rig": "8 legs on the 4 R15 limb chains (2 legs per chain)"})
G.shop_render(meshes, os.path.join(G.RENDERS, "Enemies", "Render_" + NAME + ".png"), pitch=28)
print("DONE")
