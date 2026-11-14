# Candy Cane Serpent enemy (Steal a Present!, 2026-11-14). A cobra made of red/white candy cane segments: coiled
# base on the ground, raised neck, hooded head with mint-green glowing eyes, fangs and a forked tongue.
# No limbs. Rig: Root, HumanoidRootNode, LowerTorso (coil base), UpperTorso (raised neck), Head, Jaw,
# EyeGlow (Neon), Tail1-Tail4 (the tail winding behind on the ground). Faces Blender -Y.
# The R15 enemy animator expects arms/legs: this one needs its own slither style later (sway Tail*, bob neck).
# Run: blender --background --factory-startup --python build_candyserpent.py
import sys, os, math
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy
import gear_lib as G

NAME = "CandySerpent"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(210, 28, 40), (246, 244, 248), (90, 255, 170), (30, 26, 32), (255, 120, 150), (40, 150, 80)]
RED, WHITE, MINT, BLACK, TONGUE, GREEN = range(len(PAL))
R = 0.55          # body radius

# tail path on the ground behind the coil (x, y)
TAIL = [(0.0, 1.2), (1.2, 2.2), (0.6, 3.5), (-0.8, 4.3), (-1.6, 5.4)]

BONES = [
    ('Root', None, (0, 0, 0), (0, 0, 0.6)),
    ('HumanoidRootNode', 'Root', (0, 0, 1.0), (0, 0, 1.6)),
    ('LowerTorso', 'HumanoidRootNode', (0, 0.3, 0.6), (0, -0.6, 1.2)),
    ('UpperTorso', 'LowerTorso', (0, -0.6, 1.2), (0, -1.1, 4.0)),
    ('Head', 'UpperTorso', (0, -1.1, 4.0), (0, -2.4, 4.4)),
    ('Jaw', 'Head', (0, -1.6, 3.95), (0, -2.5, 3.8)),
    ('EyeGlow', 'Head', (0, -2.0, 4.55), (0, -2.3, 4.55)),
]
prev = 'LowerTorso'
for i in range(4):
    (x0, y0), (x1, y1) = TAIL[i], TAIL[i + 1]
    BONES.append(('Tail%d' % (i + 1), prev, (x0, y0, R * 0.9), (x1, y1, R * 0.9)))
    prev = 'Tail%d' % (i + 1)


def striped_path(b, bone, pts, r0, r1, seg_len=0.45):
    """Chain of short cylinders along pts, alternating red / white, radius r0 -> r1."""
    total = sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
    done, k = 0.0, 0
    for i in range(len(pts) - 1):
        p0, p1 = pts[i], pts[i + 1]
        L = math.dist(p0, p1)
        n = max(1, round(L / seg_len))
        for j in range(n):
            a = [p0[c] + (p1[c] - p0[c]) * j / n for c in range(3)]
            c2 = [p0[c] + (p1[c] - p0[c]) * (j + 1) / n for c in range(3)]
            t = (done + L * (j + 0.5) / n) / total
            r = r0 + (r1 - r0) * t
            b.tube(bone, a, c2, r, RED if k % 2 == 0 else WHITE, segs=8)
            b.ball(bone, c2, r, RED if k % 2 == 0 else WHITE, segs=8, rings=4)
            k += 1
        done += L


def build():
    b = G.Builder(PAL)
    # coil base: a ring of segments on the ground around the neck base
    coil = [(math.cos(a) * 1.1, 0.3 + math.sin(a) * 1.1, R) for a in [i * math.pi / 5 for i in range(11)]]
    striped_path(b, 'LowerTorso', coil, R * 1.15, R * 1.1)
    striped_path(b, 'LowerTorso', [(1.1, 0.3, R), (0.4, -0.6, 0.9)], R * 1.1, R * 1.05)
    # raised neck (curves up and forward)
    neck = [(0.4, -0.6, 0.9), (0.15, -0.9, 1.8), (0, -0.85, 2.8), (0, -1.0, 3.6), (0, -1.2, 4.0)]
    striped_path(b, 'UpperTorso', neck, R * 1.05, R * 0.85)
    # cobra hood (green with candy dots) behind the head
    b.ball('UpperTorso', (0, -0.95, 3.6), 1.0, GREEN, segs=10, rings=6, scale=(1.25, 0.25, 1.1))
    for x, z in ((0.55, 3.8), (-0.55, 3.8), (0.7, 3.3), (-0.7, 3.3)):
        b.ball('UpperTorso', (x, -1.2, z), 0.14, WHITE, segs=6, rings=4)
    # head
    b.box('Head', (0, -1.75, 4.3), (1.15, 1.4, 0.7), RED, bev=0.25)
    b.box('Head', (0, -2.3, 4.25), (0.8, 0.5, 0.5), WHITE, bev=0.15)
    for sx in (1, -1):
        b.box('Head', (0.45 * sx, -1.2, 4.62), (0.3, 0.5, 0.12), WHITE, (0, 0, 15 * sx), 0.03)   # head stripes
        b.box('EyeGlow', (0.38 * sx, -2.15, 4.55), (0.3, 0.12, 0.2), MINT, (0, 0, -15 * sx), 0.04)
        b.box('Head', (0.38 * sx, -2.2, 4.72), (0.38, 0.12, 0.08), BLACK, (0, -20 * sx, 0), 0)
        b.cyl('Head', (0.22 * sx, -2.45, 3.92), 0.07, 0.35, WHITE, r2=0.01, segs=6)               # fangs
    b.box('Jaw', (0, -2.0, 3.85), (0.9, 1.1, 0.25), RED, bev=0.08)
    b.box('Jaw', (0, -2.0, 3.98), (0.7, 0.9, 0.04), BLACK, bev=0)
    b.strut('Jaw', (0, -2.4, 3.95), (0, -3.0, 3.85), 0.08, TONGUE)                                 # forked tongue
    for sx in (1, -1):
        b.strut('Jaw', (0, -3.0, 3.85), (0.12 * sx, -3.25, 3.8), 0.06, TONGUE)
    # tail on the ground
    for i in range(4):
        (x0, y0), (x1, y1) = TAIL[i], TAIL[i + 1]
        r0 = R * (1.05 - 0.2 * i)
        striped_path(b, 'Tail%d' % (i + 1), [(x0, y0, r0), (x1, y1, r0 - 0.1)], r0, r0 - 0.1)
    b.cyl('Tail4', (-1.75, 5.65, 0.3), 0.18, 0.5, WHITE, r2=0.02, segs=6, rot=(-60, 0, 30))
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
arm, meshes = G.build_rig(NAME, BONES, b, PAL, FOLDER)
G.finish_rig(NAME, arm, meshes, FOLDER, {"EyeGlow": "Neon (mint)", "rig": "no limbs: needs a slither style"})
G.shop_render(meshes, os.path.join(G.RENDERS, "Enemies", "Render_" + NAME + ".png"))
print("DONE")
