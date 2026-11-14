# Reindeer mount (Steal a Present!, 2026-11-14). Rider sits astride the saddle. Faces Blender -Y.
# NO red nose (IP rule: no Rudolph likeness) - the nose is dark brown.
# Run: blender --background --factory-startup --python build_reindeer.py
# Meshes: SM_Equip_Reindeer (body, neck, head, antlers, saddle, harness, tail)
#         SM_Equip_Reindeer_LegFL / LegFR / LegBL / LegBR (swing around the hinge at the top, see Reindeer_info.json)
import sys, os
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy
import gear_lib as G

ITEM = "Reindeer"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(132, 84, 48), (96, 58, 32), (232, 220, 200), (60, 40, 28), (200, 30, 40), (255, 205, 60),
       (25, 120, 60), (30, 28, 34), (238, 240, 246)]
FUR, FURD, CREAM, HOOF, RED, GOLD, GREEN, BLACK, WHITE = range(len(PAL))
SEAT_TOP = 3.05
LEG_TOP = 2.05
LEGS = {"FL": (0.62, -1.45), "FR": (-0.62, -1.45), "BL": (0.62, 1.35), "BR": (-0.62, 1.35)}


def leg(b, name, x, y, back):
    o = "SM_Equip_Reindeer_Leg" + name
    b.box(o, (x, y + (0.08 if back else 0), LEG_TOP - 0.45), (0.5, 0.62, 0.95), FUR, bev=0.08)   # upper leg
    b.box(o, (x, y + (0.15 if back else -0.05), 0.85), (0.3, 0.32, 1.0), FURD, (12 if back else -5, 0, 0), 0.05)
    b.box(o, (x, y, 0.16), (0.36, 0.42, 0.32), HOOF, bev=0.04)                                         # hoof
    b.box(o, (x, y + 0.05, 0.38), (0.4, 0.46, 0.14), CREAM, bev=0.03)                                  # fur cuff


def build():
    b = G.Builder(PAL)
    O = "SM_Equip_Reindeer"
    # body
    b.box(O, (0, 0, 2.35), (1.55, 3.6, 1.3), FUR, bev=0.25)
    b.box(O, (0, -0.1, 1.82), (1.25, 3.0, 0.4), CREAM, bev=0.15)                  # belly
    b.box(O, (0, -1.6, 2.5), (1.45, 0.9, 1.25), FUR, bev=0.2)                     # chest
    b.box(O, (0, -1.95, 2.25), (1.0, 0.4, 0.8), CREAM, bev=0.12)                  # chest fluff
    b.box(O, (0, 1.95, 2.55), (0.45, 0.35, 0.55), CREAM, (-25, 0, 0), 0.1)        # tail
    # neck + head
    b.strut(O, (0, -1.75, 2.75), (0, -2.35, 3.95), 0.75, FUR)
    b.box(O, (0, -2.45, 4.15), (0.95, 1.0, 0.85), FUR, bev=0.15)                  # head
    b.box(O, (0, -3.05, 3.95), (0.68, 0.8, 0.55), FURD, bev=0.12)                 # muzzle
    b.box(O, (0, -3.45, 4.05), (0.38, 0.14, 0.26), HOOF, bev=0.05)                # dark brown nose (not red)
    for sx in (1, -1):
        b.box(O, (0.36 * sx, -2.9, 4.3), (0.16, 0.12, 0.2), BLACK, bev=0.03)      # eyes
        b.box(O, (0.38 * sx, -2.95, 4.36), (0.06, 0.06, 0.06), WHITE, bev=0)
        b.box(O, (0.62 * sx, -2.2, 4.45), (0.5, 0.18, 0.3), FUR, (0, 25 * sx, -20 * sx), 0.06)   # ears
        # antlers
        base = (0.3 * sx, -2.25, 4.55)
        b.strut(O, base, (0.75 * sx, -2.05, 5.5), 0.14, CREAM)
        b.strut(O, (0.75 * sx, -2.05, 5.5), (1.25 * sx, -2.2, 6.05), 0.12, CREAM)
        b.strut(O, (0.6 * sx, -2.1, 5.15), (0.65 * sx, -2.6, 5.75), 0.1, CREAM)
        b.strut(O, (0.95 * sx, -2.1, 5.75), (0.95 * sx, -2.55, 6.3), 0.1, CREAM)
        b.strut(O, (1.1 * sx, -2.15, 5.9), (1.55 * sx, -1.85, 6.25), 0.09, CREAM)
    # harness: red collar with gold bells
    b.cyl(O, (0, -2.0, 3.25), 0.5, 0.22, RED, segs=10, rot=(55, 0, 0))
    for i, x in enumerate((-0.35, 0, 0.35)):
        b.ball(O, (x, -2.4, 2.95 - 0.05 * abs(i - 1)), 0.13, GOLD, segs=8, rings=5)
    # saddle (rider sits here) on a green blanket
    b.box(O, (0, 0.15, 3.0), (1.7, 1.7, 0.08), GREEN, bev=0)
    b.box(O, (0, 0.15, 2.97), (1.78, 1.78, 0.06), GOLD, bev=0)
    b.box(O, (0, 0.2, SEAT_TOP - 0.1), (1.05, 1.3, 0.25), RED, bev=0.08)
    b.box(O, (0, -0.45, SEAT_TOP + 0.08), (0.7, 0.2, 0.3), RED, (-15, 0, 0), 0.06)  # front pommel
    b.box(O, (0, 0.85, SEAT_TOP + 0.05), (0.95, 0.2, 0.32), RED, (20, 0, 0), 0.06)   # cantle
    for sx in (1, -1):                                                              # stirrups
        b.strut(O, (0.75 * sx, 0.1, 2.95), (0.85 * sx, 0.1, 1.55), 0.06, BLACK)
        b.box(O, (0.85 * sx, 0.1, 1.5), (0.3, 0.32, 0.08), GOLD, bev=0)
    # reins from the muzzle to in front of the saddle
    for sx in (1, -1):
        b.strut(O, (0.36 * sx, -3.0, 3.95), (0.3 * sx, -0.55, 3.45), 0.05, RED)
    for name, (x, y) in LEGS.items():
        leg(b, name, x, y, name[0] == "B")
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
hinges = {"Leg" + n: (x, y, LEG_TOP) for n, (x, y) in LEGS.items()}
meta = {"kind": "Mount, rider sits astride", "seat_top_z": SEAT_TOP, "rider_hips_y": 0.2,
        "stirrups_z": 1.5, "stirrups_x": 0.85, "reins_hands_blender": [[0.3, -0.55, 3.45], [-0.3, -0.55, 3.45]]}
objs = G.finish_static(b, ITEM, FOLDER, "SM_Equip_" + ITEM, meta, hinges)
G.shop_render(objs, os.path.join(G.RENDERS, "Equipment", "Render_" + ITEM + ".png"))
print("DONE")
