# Candy Cane Pogo stick (Steal a Present!, 2026-11-14). Rider STANDS on the foot pegs and holds the handlebar,
# bouncing. Faces Blender -Y (the handle bar runs along X).
# Run: blender --background --factory-startup --python build_candypogo.py
# Meshes: SM_Equip_CandyPogo         shaft, handlebar, pegs, bow
#         SM_Equip_CandyPogo_Spring  spring + plunger + rubber tip at the bottom: squash it on Y (Studio) per bounce
import sys, os
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy
import gear_lib as G

ITEM = "CandyPogo"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(210, 30, 40), (245, 245, 250), (25, 130, 60), (255, 205, 60), (196, 206, 218), (35, 37, 45)]
RED, WHITE, GREEN, GOLD, STEEL, DARK = range(len(PAL))
PEG_TOP = 1.45
GRIP_Z = 4.35
GRIP_X = 0.95


def build():
    b = G.Builder(PAL)
    O, S = "SM_Equip_CandyPogo", "SM_Equip_CandyPogo_Spring"
    # candy cane shaft (alternating red / white segments, slight twist look)
    z = PEG_TOP - 0.1
    i = 0
    while z < GRIP_Z - 0.05:
        h = min(0.3, GRIP_Z - 0.05 - z)
        b.cyl(O, (0, 0, z + h / 2), 0.19, h, RED if i % 2 == 0 else WHITE, segs=10, rot=(0, 0, i * 18))
        z += h
        i += 1
    # cane hook on top (curls toward +Y, behind the rider's hands)
    b.tube(O, (0, 0, GRIP_Z), (0, 0.25, GRIP_Z + 0.45), 0.18, WHITE, segs=10)
    b.tube(O, (0, 0.25, GRIP_Z + 0.45), (0, 0.65, GRIP_Z + 0.5), 0.18, RED, segs=10)
    b.tube(O, (0, 0.65, GRIP_Z + 0.5), (0, 0.85, GRIP_Z + 0.2), 0.18, WHITE, segs=10)
    # handlebar (green with white grips)
    b.cyl(O, (0, 0, GRIP_Z), 0.09, 2 * GRIP_X + 0.2, GREEN, axis='X', segs=8)
    for sx in (1, -1):
        b.cyl(O, (GRIP_X * sx, 0, GRIP_Z), 0.13, 0.42, WHITE, axis='X', segs=8)
        b.cyl(O, ((GRIP_X + 0.24) * sx, 0, GRIP_Z), 0.15, 0.06, RED, axis='X', segs=8)
    # gold bow under the handlebar
    for sx in (1, -1):
        b.box(O, (0.2 * sx, -0.2, GRIP_Z - 0.35), (0.34, 0.1, 0.24), GOLD, (0, 35 * sx, 0), 0.02)
    b.ball(O, (0, -0.21, GRIP_Z - 0.35), 0.1, GOLD, segs=8, rings=5)
    # foot pegs (rider stands here)
    b.box(O, (0, 0, PEG_TOP - 0.12), (0.5, 0.5, 0.24), GOLD, bev=0.04)              # peg block
    for sx in (1, -1):
        b.box(O, (0.5 * sx, 0, PEG_TOP - 0.06), (0.62, 0.55, 0.12), GREEN, bev=0.03)
        b.box(O, (0.82 * sx, 0, PEG_TOP - 0.06), (0.06, 0.58, 0.16), GOLD, bev=0)
    # spring unit (separate)
    b.cyl(S, (0, 0, PEG_TOP - 0.32), 0.24, 0.16, STEEL, segs=10)
    for k in range(6):
        b.cyl(S, (0, 0, 0.42 + k * 0.13), 0.21, 0.05, GOLD, segs=10, rot=(8 if k % 2 else -8, 0, 0))
    b.cyl(S, (0, 0, 0.75), 0.1, 0.8, STEEL, segs=8)                                 # plunger
    b.cyl(S, (0, 0, 0.18), 0.17, 0.36, DARK, r2=0.13, segs=8)                       # rubber tip
    b.ball(S, (0, 0, 0.06), 0.15, DARK, segs=8, rings=4, scale=(1, 1, 0.6))
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
meta = {"kind": "Mount, rider STANDS on the pegs (feet at peg top), hands on the grips, bounce animation",
        "peg_top_z": PEG_TOP, "feet_x": 0.5, "grips_blender": [[GRIP_X, 0, GRIP_Z], [-GRIP_X, 0, GRIP_Z]],
        "spring": "SM_Equip_CandyPogo_Spring: squash/stretch on the vertical axis per bounce"}
objs = G.finish_static(b, ITEM, FOLDER, "SM_Equip_" + ITEM, meta, {"Spring": (0, 0, PEG_TOP - 0.4)})
G.shop_render(objs, os.path.join(G.RENDERS, "Equipment", "Render_" + ITEM + ".png"), pitch=14)
print("DONE")
