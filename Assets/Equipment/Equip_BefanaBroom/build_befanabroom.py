# Befana's Broom (Steal a Present!, 2026-11-14). Italian Christmas folklore witch broom: rider sits astride the
# handle and the broom hovers. Faces Blender -Y (handle tip at the front, bristles behind).
# Run: blender --background --factory-startup --python build_befanabroom.py
# Meshes: SM_Equip_BefanaBroom           handle, binding, seat cushion, lantern hook, ribbons
#         SM_Equip_BefanaBroom_Bristles  the straw brush: sway it a little while flying
#         SM_Equip_BefanaBroom_Glow      lantern glass + star: Neon in Studio
import sys, os
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy
import gear_lib as G

ITEM = "BefanaBroom"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(120, 74, 40), (86, 52, 28), (230, 186, 90), (200, 150, 60), (200, 30, 40), (25, 120, 60),
       (255, 205, 60), (255, 230, 140), (35, 37, 45)]
WOOD, WOODD, STRAW, STRAWD, RED, GREEN, GOLD, GLOW, DARK = range(len(PAL))
HANDLE_Z = 1.0      # the handle axis (lowest point of the model is the bristle tips at z 0)
SEAT_Y = 0.6


def build():
    b = G.Builder(PAL)
    O, BR, GL = "SM_Equip_BefanaBroom", "SM_Equip_BefanaBroom_Bristles", "SM_Equip_BefanaBroom_Glow"
    # handle (slightly crooked wooden pole)
    b.tube(O, (0, -3.2, HANDLE_Z + 0.25), (0, -1.0, HANDLE_Z + 0.05), 0.12, WOOD, segs=8)
    b.tube(O, (0, -1.0, HANDLE_Z + 0.05), (0, 1.9, HANDLE_Z), 0.13, WOOD, segs=8)
    b.ball(O, (0, -3.25, HANDLE_Z + 0.27), 0.17, WOODD, segs=8, rings=5)                # knob
    for y in (-2.6, -1.8, -0.4):
        b.cyl(O, (0, y, HANDLE_Z + 0.1 - 0.04 * y), 0.15, 0.1, WOODD, axis='Y', segs=8)  # knots
    # red seat cushion with gold trim (rider sits here)
    b.box(O, (0, SEAT_Y, HANDLE_Z + 0.2), (0.75, 1.1, 0.24), RED, bev=0.08)
    b.box(O, (0, SEAT_Y, HANDLE_Z + 0.07), (0.8, 1.15, 0.05), GOLD, bev=0)
    for sx in (1, -1):                                                                  # foot loops
        b.strut(O, (0.35 * sx, SEAT_Y - 0.4, HANDLE_Z + 0.05), (0.55 * sx, SEAT_Y - 0.6, HANDLE_Z - 0.75), 0.05, DARK)
        b.box(O, (0.58 * sx, SEAT_Y - 0.62, HANDLE_Z - 0.78), (0.32, 0.28, 0.06), GOLD, bev=0)
    # binding where the bristles start
    for k, col in enumerate((RED, GREEN, RED)):
        b.cyl(O, (0, 1.95 + k * 0.16, HANDLE_Z), 0.26 + k * 0.03, 0.12, col, axis='Y', segs=10)
    # ribbons trailing from the binding
    for sx in (1, -1):
        b.box(O, (0.25 * sx, 2.3, HANDLE_Z - 0.35), (0.08, 0.5, 0.06), RED, (40, 0, 10 * sx), 0)
    # bristles (separate): bundles fanning out
    for i in range(9):
        a = (i / 8 - 0.5) * 1.2
        x0 = 0.2 * (i / 8 - 0.5)
        b.strut(BR, (x0, 2.2, HANDLE_Z), (x0 + a * 0.9, 3.9, HANDLE_Z - 0.55 + 0.12 * (i % 3)), 0.16,
                STRAW if i % 2 == 0 else STRAWD, h=0.12)
        b.strut(BR, (x0 * 0.6, 2.2, HANDLE_Z + 0.05), (x0 + a * 0.7, 3.8, HANDLE_Z + 0.2 - 0.08 * (i % 3)), 0.14,
                STRAWD if i % 2 == 0 else STRAW, h=0.12)
    b.cyl(BR, (0, 3.1, HANDLE_Z - 0.15), 0.42, 1.8, STRAW, axis='Y', r2=0.62, segs=8)
    # lantern hanging from the front + star on the tip
    b.strut(O, (0, -2.7, HANDLE_Z + 0.15), (0, -2.75, HANDLE_Z - 0.35), 0.04, DARK)
    b.box(O, (0, -2.75, HANDLE_Z - 0.4), (0.3, 0.3, 0.06), DARK, bev=0)
    b.box(O, (0, -2.75, HANDLE_Z - 0.82), (0.32, 0.32, 0.06), DARK, bev=0)
    b.box(GL, (0, -2.75, HANDLE_Z - 0.61), (0.24, 0.24, 0.36), GLOW, bev=0.02)
    b.box(GL, (0, -3.42, HANDLE_Z + 0.32), (0.08, 0.3, 0.3), GOLD, (45, 0, 0), 0)
    b.box(GL, (0, -3.42, HANDLE_Z + 0.32), (0.08, 0.32, 0.12), GOLD, bev=0)
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
meta = {"kind": "Mount, rider sits astride the handle and hovers (raise GearHeight to float)",
        "seat_top_z": HANDLE_Z + 0.32, "seat_y": SEAT_Y, "foot_loops_z": HANDLE_Z - 0.78, "foot_loops_x": 0.58,
        "hands_blender": [[0.12, -0.55, HANDLE_Z + 0.1], [-0.12, -0.85, HANDLE_Z + 0.12]],
        "glow": "SM_Equip_BefanaBroom_Glow: Neon (lantern + star)"}
objs = G.finish_static(b, ITEM, FOLDER, "SM_Equip_" + ITEM, meta, {"Bristles": (0, 2.2, HANDLE_Z)})
G.shop_render(objs, os.path.join(G.RENDERS, "Equipment", "Render_" + ITEM + ".png"))
print("DONE")
