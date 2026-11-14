# Jetpack equipment (Steal a Present!, 2026-11-14). Worn on the back (new Kind "Back": weld to the UpperTorso).
# Faces Blender -Y like the wearer; the pack's front plate touches the back at y = BACK_Y.
# Run: blender --background --factory-startup --python build_jetpack.py
# Output: SM_Equip_Jetpack.fbx/.blend, T_Jetpack.png, Jetpack_info.json, Renders/Equipment/Render_Jetpack.png
#   SM_Equip_Jetpack         tanks, frame, straps, nozzles, fins, star
#   SM_Equip_Jetpack_Flames  two flame cones under the nozzles: Neon in Studio, scale/flicker while flying
import sys, os
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy
import gear_lib as G

ITEM = "Jetpack"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(200, 30, 40), (238, 240, 246), (255, 205, 60), (25, 120, 60), (35, 37, 45), (120, 128, 140),
       (196, 206, 218), (255, 150, 40), (255, 230, 120)]
RED, WHITE, GOLD, GREEN, DARK, METAL, STEEL, FLAME, FLAME2 = range(len(PAL))
BACK_Y = 0.0          # contact plane with the wearer's back (the pack extends to +Y)
TANK_X = 0.55
TANK_R = 0.42
TANK_Z0, TANK_Z1 = 0.55, 2.35


def build():
    b = G.Builder(PAL)
    O, F = "SM_Equip_Jetpack", "SM_Equip_Jetpack_Flames"
    # back plate + harness frame
    b.box(O, (0, BACK_Y + 0.1, 1.45), (1.7, 0.2, 1.9), METAL, bev=0.05)
    b.box(O, (0, BACK_Y + 0.22, 1.45), (0.5, 0.12, 1.5), DARK, bev=0.03)
    for sx in (1, -1):  # shoulder straps (go over the shoulders toward the front)
        b.box(O, (0.55 * sx, BACK_Y - 0.25, 2.42), (0.24, 0.7, 0.12), DARK, (-20, 0, 0), 0.02)
        b.box(O, (0.55 * sx, BACK_Y - 0.55, 2.2), (0.24, 0.1, 0.5), DARK, bev=0.02)
        b.box(O, (0.55 * sx, BACK_Y - 0.55, 2.05), (0.18, 0.06, 0.14), GOLD, bev=0)   # buckle
    b.box(O, (0, BACK_Y - 0.08, 0.62), (1.6, 0.16, 0.18), DARK, bev=0.02)            # waist belt
    b.box(O, (0, BACK_Y - 0.18, 0.62), (0.3, 0.06, 0.22), GOLD, bev=0)
    # two candy-striped rocket tanks
    cy = BACK_Y + 0.25 + TANK_R
    for sx in (1, -1):
        x = TANK_X * sx
        h = TANK_Z1 - TANK_Z0
        b.cyl(O, (x, cy, (TANK_Z0 + TANK_Z1) / 2), TANK_R, h, RED, segs=12)
        for i in range(4):                                                            # white candy bands
            z = TANK_Z0 + 0.3 + i * 0.42
            b.cyl(O, (x, cy, z), TANK_R + 0.015, 0.12, WHITE, segs=12, rot=(0, 0, 0))
        b.cyl(O, (x, cy, TANK_Z1 + 0.22), TANK_R, 0.44, RED, r2=0.05, segs=12)        # nose cone
        b.cyl(O, (x, cy, TANK_Z1 + 0.02), TANK_R + 0.04, 0.08, GOLD, segs=12)         # gold ring
        b.cyl(O, (x, cy, TANK_Z0 - 0.02), TANK_R + 0.04, 0.08, GOLD, segs=12)
        b.cyl(O, (x, cy, TANK_Z0 - 0.25), 0.26, 0.4, STEEL, r2=0.34, segs=10)          # nozzle (wider at the bottom)
        b.cyl(O, (x, cy, TANK_Z0 - 0.47), 0.36, 0.06, DARK, segs=10)
        # fins
        b.box(O, (x + 0.42 * sx, cy, TANK_Z0 + 0.25), (0.06, 0.45, 0.55), GREEN, (0, -12 * sx, 0), 0.02)
        b.box(O, (x, cy + 0.42, TANK_Z0 + 0.25), (0.45, 0.06, 0.55), GREEN, (12, 0, 0), 0.02)
        # flames (separate)
        b.cyl(F, (x, cy, TANK_Z0 - 0.95), 0.3, 0.9, FLAME, r2=0.02, segs=8, rot=(180, 0, 0))
        b.cyl(F, (x, cy, TANK_Z0 - 0.8), 0.18, 0.55, FLAME2, r2=0.02, segs=8, rot=(180, 0, 0))
    # connector between the tanks + gold star emblem
    b.box(O, (0, cy, 1.9), (0.7, 0.3, 0.2), METAL, bev=0.03)
    b.box(O, (0, cy, 1.0), (0.7, 0.3, 0.2), METAL, bev=0.03)
    b.box(O, (0, cy + 0.22, 1.45), (0.16, 0.06, 0.6), GOLD, bev=0)
    b.box(O, (0, cy + 0.22, 1.45), (0.6, 0.06, 0.16), GOLD, bev=0)
    b.box(O, (0, cy + 0.22, 1.45), (0.36, 0.06, 0.36), GOLD, (0, 45, 0), 0)
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
meta = {
    "kind": "Back (weld to UpperTorso; pack front plate at the back of the torso)",
    "back_contact_blender": [0, BACK_Y, 1.45],
    "nozzles_blender": [[TANK_X, BACK_Y + 0.25 + TANK_R, TANK_Z0 - 0.47], [-TANK_X, BACK_Y + 0.25 + TANK_R, TANK_Z0 - 0.47]],
    "flames": "SM_Equip_Jetpack_Flames: Neon, scale on Y (Studio) while flying",
}
objs = G.finish_static(b, ITEM, FOLDER, "SM_Equip_" + ITEM, meta)
G.shop_render(objs, os.path.join(G.RENDERS, "Equipment", "Render_" + ITEM + ".png"), yaw=-140, pitch=18)
print("DONE")
