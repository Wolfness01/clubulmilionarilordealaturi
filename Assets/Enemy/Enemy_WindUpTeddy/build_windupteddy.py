# Wind-Up Teddy enemy (Steal a Present!, 2026-11-14). A huge creepy toy teddy bear: patched brown fur, mismatched
# glowing red button eyes, stitched grin, one torn ear with stuffing poking out, red bow tie, and a big brass
# wind-up key in its back. Standard R15 rig + extra bones: Jaw, EyeGlow (Neon), Key (spin it around the Studio
# Z axis = Blender Y, the axis pointing out of the back). Faces Blender -Y.
# Run: blender --background --factory-startup --python build_windupteddy.py
import sys, os
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy
import gear_lib as G

NAME = "WindUpTeddy"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(150, 96, 56), (112, 68, 38), (222, 184, 140), (200, 30, 40), (210, 170, 70), (255, 60, 50),
       (30, 26, 30), (238, 236, 228), (90, 140, 70)]
FUR, FURD, TAN, RED, BRASS, EYE, BLACK, STUFF, PATCH = range(len(PAL))

BONES = G.biped_bones(hip_z=2.6, shoulder_z=4.6, neck_z=5.0, head_top=7.3, hip_x=0.75, shoulder_x=1.55,
                      knee_z=1.5, ankle_z=0.5, elbow_z=3.75, wrist_z=2.9, hand_end_z=2.3, extra=[
                          ('Jaw', 'Head', (0, -1.0, 5.6), (0, -1.5, 5.45)),
                          ('EyeGlow', 'Head', (0, -1.25, 6.3), (0, -1.6, 6.3)),
                          ('Key', 'UpperTorso', (0, 1.1, 4.0), (0, 2.4, 4.0)),
                      ])


def build():
    b = G.Builder(PAL)
    B = b.box
    # body: round belly
    B('LowerTorso', (0, 0, 3.0), (2.3, 1.9, 1.2), FUR, bev=0.4)
    B('UpperTorso', (0, 0, 4.2), (2.6, 2.1, 1.8), FUR, bev=0.5)
    B('UpperTorso', (0, -1.0, 3.75), (1.5, 0.3, 1.6), TAN, bev=0.25)                 # belly patch
    B('UpperTorso', (0.65, -1.02, 4.5), (0.5, 0.08, 0.5), PATCH, (0, 0, 15), 0.03)   # stitched patch
    for k in range(3):
        B('UpperTorso', (0.65 - 0.2 + 0.2 * k, -1.08, 4.75), (0.04, 0.04, 0.18), BLACK, bev=0)
    for k in range(5):                                                                # belly seam
        B('UpperTorso', (0, -1.17, 3.2 + 0.2 * k), (0.2, 0.04, 0.04), BLACK, bev=0)
    # bow tie
    B('UpperTorso', (0, -1.05, 4.95), (0.35, 0.2, 0.3), RED, bev=0.05)
    for sx in (1, -1):
        B('UpperTorso', (0.42 * sx, -1.05, 4.95), (0.55, 0.15, 0.48), RED, (0, 15 * sx, 0), 0.06)
    # head
    B('Head', (0, 0, 6.1), (2.5, 2.1, 2.1), FUR, bev=0.55)
    B('Head', (0, -1.05, 5.75), (1.15, 0.5, 0.8), TAN, bev=0.2)                       # muzzle
    B('Head', (0, -1.32, 6.0), (0.45, 0.12, 0.3), BLACK, bev=0.08)                    # nose
    for k in range(5):                                                                 # stitched grin
        B('Head', (-0.45 + 0.225 * k, -1.33, 5.62 - 0.08 * abs(k - 2)), (0.16, 0.05, 0.05), BLACK, bev=0)
        B('Head', (-0.45 + 0.225 * k, -1.34, 5.62 - 0.08 * abs(k - 2)), (0.04, 0.05, 0.16), BLACK, bev=0)
    b.cyl('EyeGlow', (0.55, -1.08, 6.4), 0.27, 0.1, EYE, axis='Y', segs=10)          # button eyes
    b.cyl('EyeGlow', (-0.55, -1.08, 6.35), 0.2, 0.1, EYE, axis='Y', segs=10)         # mismatched
    for x, r in ((0.55, 0.27), (-0.55, 0.2)):
        for dx in (-0.07, 0.07):
            B('Head', (x + dx, -1.14, 6.4 if x > 0 else 6.35), (0.05, 0.04, 0.05), BLACK, bev=0)
    B('Head', (0.55, -1.1, 6.78), (0.6, 0.12, 0.12), FURD, (0, -18, 0), 0)            # angry brow
    # ears: left one torn with stuffing
    B('Head', (-1.0, -0.1, 7.2), (0.75, 0.4, 0.75), FUR, bev=0.2)
    B('Head', (-1.0, -0.3, 7.2), (0.42, 0.06, 0.42), TAN, bev=0.05)
    B('Head', (1.0, -0.1, 7.05), (0.75, 0.4, 0.45), FUR, (0, 0, -15), 0.15)
    b.ball('Head', (1.05, -0.05, 7.35), 0.22, STUFF, segs=6, rings=4)
    b.ball('Head', (1.3, -0.05, 7.28), 0.16, STUFF, segs=6, rings=4)
    B('Jaw', (0, -1.15, 5.38), (0.8, 0.35, 0.22), TAN, bev=0.06)
    # wind-up key in the back
    b.cyl('Key', (0, 1.25, 4.0), 0.14, 0.5, BRASS, axis='Y', segs=8)
    for sx in (1, -1):
        b.ball('Key', (0.55 * sx, 1.55, 4.0), 0.45, BRASS, segs=10, rings=6, scale=(1, 0.25, 0.8))
    b.cyl('Key', (0, 1.55, 4.0), 0.2, 0.3, BRASS, axis='Y', segs=8)
    # arms / legs (stubby, round paw pads)
    for side, sx in (('Left', 1), ('Right', -1)):
        x = 1.55 * sx
        B(side + 'UpperArm', (x, 0, 4.15), (0.9, 0.95, 1.2), FUR, bev=0.25)
        B(side + 'LowerArm', (x, -0.05, 3.3), (0.85, 0.9, 0.95), FUR, bev=0.22)
        B(side + 'Hand', (x, -0.1, 2.6), (0.95, 1.0, 0.75), FUR, bev=0.28)
        B(side + 'Hand', (x * 1.0, -0.6, 2.6), (0.6, 0.06, 0.5), TAN, bev=0.05)
        B(side + 'UpperLeg', (0.75 * sx, 0, 2.05), (1.0, 1.1, 1.15), FUR, bev=0.25)
        B(side + 'LowerLeg', (0.75 * sx, 0, 1.0), (0.95, 1.05, 1.0), FUR, bev=0.22)
        B(side + 'Foot', (0.75 * sx, -0.25, 0.26), (1.05, 1.45, 0.52), FUR, bev=0.22)
        B(side + 'Foot', (0.75 * sx, -0.99, 0.3), (0.7, 0.05, 0.4), TAN, bev=0.05)
    # torn seam on the right arm with stuffing
    b.ball('RightUpperArm', (-2.0, -0.25, 4.3), 0.2, STUFF, segs=6, rings=4)
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
arm, meshes = G.build_rig(NAME, BONES, b, PAL, FOLDER)
G.finish_rig(NAME, arm, meshes, FOLDER, {"EyeGlow": "Neon (button eyes)", "Key": "spin around the axis out of the back"})
G.shop_render(meshes, os.path.join(G.RENDERS, "Enemies", "Render_" + NAME + ".png"), yaw=-38)
print("DONE")
