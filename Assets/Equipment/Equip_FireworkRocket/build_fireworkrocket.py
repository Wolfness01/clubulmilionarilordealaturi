# Firework Rocket (Steal a Present!, 2026-11-14). A giant festive firework lying on its side; the rider sits
# astride it, holding two handles. Faces Blender -Y (nose at the front).
# Run: blender --background --factory-startup --python build_fireworkrocket.py
# Meshes: SM_Equip_FireworkRocket         body, nose, fins, handles, saddle, fuse, wrapping stripes
#         SM_Equip_FireworkRocket_Flame   exhaust flame cone: Neon in Studio, flicker + sparks
import sys, os
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy
import gear_lib as G

ITEM = "FireworkRocket"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(200, 30, 40), (25, 120, 60), (255, 205, 60), (238, 240, 246), (35, 37, 45), (120, 74, 40),
       (255, 150, 40), (255, 230, 120), (130, 60, 200)]
RED, GREEN, GOLD, WHITE, DARK, LEATHER, FLAME, FLAME2, PURPLE = range(len(PAL))
AXIS_Z = 1.25
R = 0.75
Y0, Y1 = -2.2, 2.4      # body tube
SEAT_TOP = AXIS_Z + R + 0.2


def build():
    b = G.Builder(PAL)
    O, F = "SM_Equip_FireworkRocket", "SM_Equip_FireworkRocket_Flame"
    L = Y1 - Y0
    b.cyl(O, (0, (Y0 + Y1) / 2, AXIS_Z), R, L, RED, axis='Y', segs=14)
    # spiral-ish wrapping: alternating gold / green rings + white stars
    for k in range(6):
        y = Y0 + 0.4 + k * 0.75
        b.cyl(O, (0, y, AXIS_Z), R + 0.02, 0.16, GOLD if k % 2 == 0 else GREEN, axis='Y', segs=14)
    for p in ((0.55, -1.2, AXIS_Z + 0.55), (-0.6, 0.3, AXIS_Z + 0.48), (0.62, 1.6, AXIS_Z + 0.45)):
        b.box(O, p, (0.26, 0.26, 0.04), WHITE, (0, 45, 45), 0)
    # nose cone (purple with a gold tip) - front is -Y
    b.cyl(O, (0, Y0 - 0.65, AXIS_Z), R, 1.3, PURPLE, axis='Y', r2=0.05, segs=14)   # tip toward -Y
    b.cyl(O, (0, Y0 - 0.05, AXIS_Z), R + 0.05, 0.14, GOLD, axis='Y', segs=14)
    b.ball(O, (0, Y0 - 1.3, AXIS_Z), 0.14, GOLD, segs=8, rings=5)
    # rear: nozzle ring + 4 fins
    b.cyl(O, (0, Y1 + 0.15, AXIS_Z), R * 0.85, 0.3, DARK, axis='Y', r2=R * 0.65, segs=14)
    for rot in ((0, 0, 0), (0, 90, 0), (0, 180, 0), (0, 270, 0)):
        b.profile(O, [(Y1 - 1.2, 0), (Y1 + 0.35, 0), (Y1 + 0.55, 0.85), (Y1 - 0.2, 0.85)], -0.05, 0.05, GREEN,
                  rot=rot, center=(0, 0, AXIS_Z))
    # fins point out radially: the profile is built in YZ starting at the axis, rotated around Y.
    # saddle + handles (rider sits astride on top)
    b.box(O, (0, 0.6, SEAT_TOP - 0.12), (0.8, 1.5, 0.24), LEATHER, bev=0.08)
    b.box(O, (0, 0.6, SEAT_TOP - 0.26), (0.9, 1.6, 0.06), GOLD, bev=0)
    for sx in (1, -1):
        b.strut(O, (0.25 * sx, -0.55, AXIS_Z + R - 0.05), (0.45 * sx, -0.75, SEAT_TOP + 0.45), 0.09, GOLD)
        b.cyl(O, (0.5 * sx, -0.78, SEAT_TOP + 0.5), 0.1, 0.32, DARK, axis='X', segs=6)
        b.box(O, (0.82 * sx, 0.3, AXIS_Z - 0.2), (0.35, 0.5, 0.08), GOLD, bev=0)           # foot rests
        b.strut(O, (0.6 * sx, 0.3, AXIS_Z - 0.1), (0.7 * sx, 0.3, AXIS_Z - 0.2), 0.08, GOLD)
    # fuse on top of the nose
    b.tube(O, (0, Y0 - 0.4, AXIS_Z + 0.55), (0.1, Y0 - 0.7, AXIS_Z + 1.05), 0.05, WHITE, segs=6)
    b.ball(O, (0.1, Y0 - 0.72, AXIS_Z + 1.1), 0.09, FLAME2, segs=6, rings=4)
    # flame (separate) out of the back (+Y)
    b.cyl(F, (0, Y1 + 1.2, AXIS_Z), 0.55, 1.8, FLAME, r2=0.05, segs=10, axis='Y', rot=(0, 0, 180))   # wide at the nozzle
    b.cyl(F, (0, Y1 + 0.9, AXIS_Z), 0.32, 1.1, FLAME2, r2=0.03, segs=8, axis='Y', rot=(0, 0, 180))
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
meta = {"kind": "Mount, rider sits astride on top", "seat_top_z": SEAT_TOP, "rider_hips_y": 0.6,
        "foot_rests_z": AXIS_Z - 0.16, "foot_rests_x": 0.82,
        "grips_blender": [[0.5, -0.78, SEAT_TOP + 0.5], [-0.5, -0.78, SEAT_TOP + 0.5]],
        "flame": "SM_Equip_FireworkRocket_Flame: Neon, flicker while moving (like the Sled turbo)"}
objs = G.finish_static(b, ITEM, FOLDER, "SM_Equip_" + ITEM, meta)
G.shop_render(objs, os.path.join(G.RENDERS, "Equipment", "Render_" + ITEM + ".png"))
print("DONE")
