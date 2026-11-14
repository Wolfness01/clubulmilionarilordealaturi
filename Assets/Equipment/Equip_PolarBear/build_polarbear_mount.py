# Polar Bear mount (Steal a Present!, 2026-11-14). A friendly riding bear (not the Plot 8 enemy): rider sits
# astride a saddle on its back. Faces Blender -Y.
# Run: blender --background --factory-startup --python build_polarbear_mount.py
# Meshes: SM_Equip_PolarBear (body, head, saddle, scarf), SM_Equip_PolarBear_LegFL/FR/BL/BR (hinge at the top)
import sys, os
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy
import gear_lib as G

ITEM = "PolarBear"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(236, 232, 220), (200, 196, 184), (30, 28, 34), (50, 110, 200), (238, 240, 246), (255, 205, 60),
       (200, 30, 40), (120, 74, 40), (255, 150, 170)]
FUR, FURD, BLACK, BLUE, WHITE, GOLD, RED, LEATHER, PINK = range(len(PAL))
SEAT_TOP = 3.55
LEG_TOP = 2.2
LEGS = {"FL": (0.85, -1.55), "FR": (-0.85, -1.55), "BL": (0.85, 1.45), "BR": (-0.85, 1.45)}


def leg(b, name, x, y):
    o = "SM_Equip_PolarBear_Leg" + name
    b.box(o, (x, y, LEG_TOP - 0.55), (0.95, 1.1, 1.2), FUR, bev=0.2)
    b.box(o, (x, y - 0.05, 0.5), (0.85, 0.95, 1.0), FUR, bev=0.18)
    b.box(o, (x, y - 0.2, 0.12), (0.9, 1.15, 0.24), FURD, bev=0.08)             # paw
    for dx in (-0.25, 0, 0.25):
        b.box(o, (x + dx, y - 0.8, 0.1), (0.14, 0.2, 0.14), BLACK, bev=0.02)      # claws


def build():
    b = G.Builder(PAL)
    O = "SM_Equip_PolarBear"
    b.box(O, (0, 0, 2.6), (2.3, 4.0, 1.9), FUR, bev=0.45)                         # body
    b.box(O, (0, -0.4, 3.3), (2.0, 1.6, 0.6), FUR, bev=0.25)                      # shoulder hump
    b.box(O, (0, 2.0, 2.75), (0.6, 0.4, 0.55), FUR, bev=0.15)                     # tail
    # head
    b.box(O, (0, -2.45, 3.15), (1.55, 1.3, 1.35), FUR, bev=0.3)
    b.box(O, (0, -3.25, 2.95), (0.9, 0.7, 0.7), FURD, bev=0.18)                   # snout
    b.box(O, (0, -3.62, 3.12), (0.42, 0.14, 0.28), BLACK, bev=0.06)               # nose
    b.box(O, (0, -3.5, 2.72), (0.4, 0.1, 0.06), BLACK, bev=0)                     # smile
    for sx in (1, -1):
        b.box(O, (0.62 * sx, -2.3, 3.95), (0.42, 0.3, 0.4), FUR, bev=0.1)         # ears
        b.box(O, (0.62 * sx, -2.44, 3.93), (0.24, 0.05, 0.22), PINK, bev=0)
        b.box(O, (0.42 * sx, -3.08, 3.42), (0.2, 0.08, 0.24), BLACK, bev=0.03)    # eyes
        b.box(O, (0.45 * sx, -3.12, 3.48), (0.07, 0.04, 0.07), WHITE, bev=0)
        b.box(O, (0.62 * sx, -3.02, 3.0), (0.22, 0.04, 0.12), PINK, bev=0)        # cheeks
    # blue knitted scarf with white stripes + gold bell
    b.cyl(O, (0, -1.85, 3.0), 0.92, 0.42, BLUE, segs=10, rot=(80, 0, 0))
    b.cyl(O, (0, -1.86, 3.0), 0.94, 0.1, WHITE, segs=10, rot=(80, 0, 0))
    b.box(O, (0.6, -2.2, 2.25), (0.4, 0.14, 0.9), BLUE, (0, 0, -10), 0.04)
    b.box(O, (0.6, -2.22, 1.9), (0.42, 0.15, 0.1), WHITE, (0, 0, -10), 0)
    b.ball(O, (0, -2.55, 2.45), 0.17, GOLD, segs=8, rings=5)
    # saddle
    b.box(O, (0, 0.25, 3.5), (2.1, 1.9, 0.1), RED, bev=0)                         # blanket
    b.box(O, (0, 0.25, 3.47), (2.18, 1.98, 0.06), GOLD, bev=0)
    b.box(O, (0, 0.3, SEAT_TOP - 0.05), (1.1, 1.3, 0.25), LEATHER, bev=0.08)
    b.box(O, (0, -0.4, SEAT_TOP + 0.15), (0.75, 0.22, 0.32), LEATHER, (-15, 0, 0), 0.06)
    b.cyl(O, (0, -0.4, SEAT_TOP + 0.38), 0.1, 0.25, GOLD, segs=8)                 # grip horn
    b.box(O, (0, 0.98, SEAT_TOP + 0.1), (1.0, 0.22, 0.35), LEATHER, (20, 0, 0), 0.06)
    for sx in (1, -1):
        b.strut(O, (1.1 * sx, 0.3, 3.45), (1.2 * sx, 0.3, 1.9), 0.07, LEATHER)
        b.box(O, (1.22 * sx, 0.3, 1.85), (0.32, 0.36, 0.08), GOLD, bev=0)
    for name, (x, y) in LEGS.items():
        leg(b, name, x, y)
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
hinges = {"Leg" + n: (x, y, LEG_TOP) for n, (x, y) in LEGS.items()}
meta = {"kind": "Mount, rider sits astride", "seat_top_z": SEAT_TOP, "rider_hips_y": 0.3,
        "stirrups_z": 1.85, "stirrups_x": 1.22, "grip_blender": [0, -0.4, SEAT_TOP + 0.5]}
objs = G.finish_static(b, ITEM, FOLDER, "SM_Equip_" + ITEM, meta, hinges)
G.shop_render(objs, os.path.join(G.RENDERS, "Equipment", "Render_" + ITEM + ".png"))
print("DONE")
