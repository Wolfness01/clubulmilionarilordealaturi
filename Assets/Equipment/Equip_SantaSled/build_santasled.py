# Santa's Sled (equipment, Steal a Present!, 2026-11-14): a small red-and-gold sleigh pulled by two reindeer.
# The player sits in the sleigh (Sit pose, like the Sled). Faces Blender -Y (reindeer in front).
# Reindeer have dark noses (IP rule: no Rudolph likeness). Not the flying Santa event model (that one is bigger,
# carries Santa and has 4 reindeer).
# Run: blender --background --factory-startup --python build_santasled.py
# Meshes: SM_Equip_SantaSled                   sleigh, runners, seat, sack, harness, both reindeer bodies + heads
#         SM_Equip_SantaSled_Deer1LegsF / Deer1LegsB / Deer2LegsF / Deer2LegsB   leg pairs (gallop around the hinges)
#         SM_Equip_SantaSled_Glow              lanterns: Neon in Studio
import sys, os
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy
import gear_lib as G

ITEM = "SantaSled"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(200, 30, 40), (150, 18, 28), (255, 205, 60), (196, 206, 218), (238, 240, 246), (25, 120, 60),
       (132, 84, 48), (96, 58, 32), (232, 220, 200), (60, 40, 28), (30, 28, 34), (255, 230, 140), (120, 74, 40)]
RED, REDD, GOLD, STEEL, WHITE, GREEN, FUR, FURD, CREAM, HOOF, BLACK, GLOW, BROWN = range(len(PAL))
SEAT_TOP = 1.45
DEER = {"Deer1": -3.4, "Deer2": -6.1}     # reindeer body centre y (one behind the other)
DEER_LEG_TOP = 1.45


def reindeer(b, name, y):
    O = "SM_Equip_SantaSled"
    b.box(O, (0, y, 1.7), (0.95, 2.2, 0.85), FUR, bev=0.18)
    b.box(O, (0, y - 0.1, 1.33), (0.75, 1.8, 0.2), CREAM, bev=0.08)
    b.strut(O, (0, y - 1.0, 1.95), (0, y - 1.35, 2.75), 0.5, FUR)
    b.box(O, (0, y - 1.45, 2.9), (0.62, 0.7, 0.58), FUR, bev=0.12)
    b.box(O, (0, y - 1.85, 2.75), (0.45, 0.55, 0.38), FURD, bev=0.08)
    b.box(O, (0, y - 2.12, 2.82), (0.25, 0.1, 0.18), HOOF, bev=0.03)              # dark nose
    b.box(O, (0, y + 1.15, 1.9), (0.3, 0.25, 0.35), CREAM, (-25, 0, 0), 0.06)    # tail
    for sx in (1, -1):
        b.box(O, (0.24 * sx, -1.72 + y, 3.0), (0.1, 0.08, 0.14), BLACK, bev=0.02)
        b.box(O, (0.42 * sx, y - 1.3, 3.08), (0.32, 0.12, 0.2), FUR, (0, 25 * sx, -20 * sx), 0.04)
        b.strut(O, (0.2 * sx, y - 1.3, 3.15), (0.5 * sx, y - 1.15, 3.8), 0.09, CREAM)
        b.strut(O, (0.5 * sx, y - 1.15, 3.8), (0.85 * sx, y - 1.25, 4.15), 0.08, CREAM)
        b.strut(O, (0.42 * sx, y - 1.2, 3.55), (0.45 * sx, y - 1.55, 3.95), 0.07, CREAM)
    b.cyl(O, (0, y - 1.05, 2.1), 0.36, 0.16, RED, segs=10, rot=(55, 0, 0))       # collar
    b.ball(O, (0, y - 1.32, 1.88), 0.1, GOLD, segs=8, rings=5)
    b.box(O, (0, y + 0.1, 2.15), (1.0, 0.5, 0.08), RED, bev=0)                    # harness band
    for part, dy, back in (("LegsF", -0.7, False), ("LegsB", 0.75, True)):
        o = "SM_Equip_SantaSled_" + name + part
        for sx in (1, -1):
            x = 0.32 * sx
            b.box(o, (x, y + dy, DEER_LEG_TOP - 0.3), (0.3, 0.4, 0.62), FUR, bev=0.05)
            b.box(o, (x, y + dy + (0.08 if back else 0), 0.62), (0.2, 0.22, 0.7), FURD, (10 if back else -4, 0, 0), 0.03)
            b.box(o, (x, y + dy, 0.11), (0.24, 0.28, 0.22), HOOF, bev=0.03)


def build():
    b = G.Builder(PAL)
    O, GL = "SM_Equip_SantaSled", "SM_Equip_SantaSled_Glow"
    # runners (curl up at the front)
    for sx in (1, -1):
        x = 0.95 * sx
        b.profile(O, [(2.0, 0.0), (-1.6, 0.0), (-2.15, 0.2), (-2.35, 0.65), (-2.15, 0.95), (-1.95, 0.8),
                      (-2.1, 0.62), (-1.95, 0.28), (-1.55, 0.12), (2.0, 0.12)], x - 0.08, x + 0.08, GOLD)
        for y in (-1.1, 0.0, 1.1):
            b.strut(O, (x, y, 0.1), (x * 0.9, y, 0.55), 0.1, GOLD)
    # sleigh body: curved red shell (side profile), dark red inside
    shell = [(-1.65, 0.5), (1.9, 0.5), (2.15, 1.3), (2.05, 2.05), (1.6, 2.15), (1.25, 1.55), (-0.9, 1.45),
             (-1.5, 1.75), (-1.95, 1.55), (-1.85, 0.9)]
    b.profile(O, shell, -0.95, -0.75, RED)
    b.profile(O, shell, 0.75, 0.95, RED)
    b.box(O, (0, 0.15, 0.6), (1.7, 3.5, 0.2), REDD, bev=0)                         # floor
    b.box(O, (0, -1.75, 1.15), (1.7, 0.18, 1.1), RED, (8, 0, 0), 0.04)            # front panel
    b.box(O, (0, 1.95, 1.4), (1.7, 0.2, 1.5), RED, (-10, 0, 0), 0.04)             # back rest
    for sx in (1, -1):                                                             # gold trim
        b.box(O, (0.97 * sx, 0.1, 1.5), (0.04, 2.8, 0.12), GOLD, bev=0)
        b.ball(O, (0.97 * sx, -1.85, 1.62), 0.16, GOLD, segs=8, rings=5)
        b.ball(O, (0.97 * sx, 1.9, 2.12), 0.18, GOLD, segs=8, rings=5)
    b.box(O, (0, 0.85, SEAT_TOP - 0.12), (1.5, 1.2, 0.24), GREEN, bev=0.08)        # seat cushion
    b.box(O, (0, 0.85, SEAT_TOP - 0.26), (1.55, 1.25, 0.05), WHITE, bev=0)
    # sack of presents behind the seat
    b.ball(O, (0, 2.45, 1.75), 0.75, BROWN, segs=10, rings=6, scale=(1.0, 0.8, 1.0))
    b.box(O, (0.25, 2.35, 2.55), (0.5, 0.5, 0.5), GREEN, (0, 0, 20), 0.03)
    b.box(O, (0.25, 2.35, 2.55), (0.52, 0.12, 0.52), GOLD, (0, 0, 20), 0)
    b.box(O, (-0.3, 2.55, 2.45), (0.42, 0.42, 0.42), RED, (0, 0, -15), 0.03)
    b.box(O, (-0.3, 2.55, 2.45), (0.1, 0.44, 0.44), GOLD, (0, 0, -15), 0)
    # lanterns on the front corners
    for sx in (1, -1):
        b.strut(O, (0.97 * sx, -1.85, 1.75), (0.97 * sx, -1.85, 2.15), 0.05, BLACK)
        b.box(GL, (0.97 * sx, -1.85, 2.3), (0.22, 0.22, 0.3), GLOW, bev=0.03)
        b.box(O, (0.97 * sx, -1.85, 2.5), (0.28, 0.28, 0.08), BLACK, bev=0)
    # shafts to the reindeer + reins to the driver
    for sx in (1, -1):
        b.strut(O, (0.6 * sx, -1.8, 0.95), (0.6 * sx, DEER["Deer2"] + 0.4, 1.75), 0.08, GOLD)
        b.strut(O, (0.35 * sx, 0.1, SEAT_TOP + 0.9), (0.3 * sx, DEER["Deer2"] - 1.5, 2.75), 0.04, RED)
    for name, y in DEER.items():
        reindeer(b, name, y)
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
hinges = {}
for name, y in DEER.items():
    hinges[name + "LegsF"] = (0, y - 0.7, DEER_LEG_TOP)
    hinges[name + "LegsB"] = (0, y + 0.75, DEER_LEG_TOP)
meta = {"kind": "Mount, rider SITS in the sleigh (Sit pose like the Sled)", "seat_top_z": SEAT_TOP,
        "rider_hips_y": 0.85, "reins_hands_blender": [[0.35, 0.1, SEAT_TOP + 0.9], [-0.35, 0.1, SEAT_TOP + 0.9]],
        "note": "long model (~9 studs): the reindeer run ahead of the rider; check trail / FX offsets",
        "glow": "SM_Equip_SantaSled_Glow: Neon lanterns"}
objs = G.finish_static(b, ITEM, FOLDER, "SM_Equip_" + ITEM, meta, hinges)
G.shop_render(objs, os.path.join(G.RENDERS, "Equipment", "Render_" + ITEM + ".png"))
print("DONE")
