# Frost Zombie enemy (Steal a Present!, 2026-11-14). A frozen zombie in a torn Christmas sweater: pale ice-blue
# skin, icicles hanging from the chin and arms, an ice block frozen on the left shoulder and arm, glowing cyan
# eyes, open jaw, ragged trousers, one bare foot. Standard R15 rig + Jaw (+X opens), EyeGlow (Neon).
# Faces Blender -Y.
# Run: blender --background --factory-startup --python build_frostzombie.py
import sys, os
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy
import gear_lib as G

NAME = "FrostZombie"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(150, 190, 210), (110, 150, 175), (150, 24, 34), (25, 105, 55), (238, 240, 246), (60, 60, 78),
       (130, 225, 255), (190, 240, 255), (30, 28, 34), (90, 60, 50)]
SKIN, SKIND, RED, GREEN, WHITE, PANTS, ICE, GLOW, BLACK, BROWN = range(len(PAL))

BONES = G.biped_bones(hip_z=3.0, shoulder_z=5.25, neck_z=5.6, head_top=7.0, hip_x=0.55, shoulder_x=1.35,
                      knee_z=1.75, ankle_z=0.45, elbow_z=4.15, wrist_z=3.05, hand_end_z=2.4, extra=[
                          ('Jaw', 'Head', (0, -0.35, 5.95), (0, -0.85, 5.75)),
                          ('EyeGlow', 'Head', (0, -0.6, 6.4), (0, -0.9, 6.4)),
                      ])


def build():
    b = G.Builder(PAL)
    B = b.box
    # torso: torn red sweater with green / white pattern
    B('LowerTorso', (0, 0, 3.35), (1.7, 0.95, 0.75), PANTS, bev=0.08)
    B('LowerTorso', (0, -0.05, 3.7), (1.8, 1.05, 0.25), BROWN, bev=0.04)              # belt
    B('UpperTorso', (0, 0.05, 4.65), (2.0, 1.1, 1.8), RED, bev=0.12)
    B('UpperTorso', (0, -0.52, 4.95), (1.95, 0.06, 0.3), WHITE, bev=0)                # sweater band
    for k in range(5):                                                                 # zigzag pattern
        B('UpperTorso', (-0.8 + 0.4 * k, -0.53, 4.55), (0.22, 0.06, 0.22), GREEN, (0, 45, 0), 0)
    B('UpperTorso', (0.45, -0.56, 4.05), (0.5, 0.06, 0.55), SKIND, (0, 10, 0), 0)     # torn hole
    B('UpperTorso', (-0.6, -0.4, 3.9), (0.5, 0.3, 0.2), RED, (0, 0, 20), 0)            # ragged hem
    B('UpperTorso', (0, 0.05, 5.62), (0.7, 0.6, 0.3), SKIN, bev=0.08)                  # neck
    # head (tilted, hollow cheeks)
    B('Head', (0, -0.05, 6.35), (1.25, 1.2, 1.3), SKIN, (0, 6, 0), 0.2)
    B('Head', (0.3, 0.0, 7.0), (0.6, 0.6, 0.2), WHITE, (0, 6, 0), 0.06)               # frost patch on the scalp
    B('Head', (-0.35, -0.05, 6.98), (0.45, 0.8, 0.14), BLACK, (0, 6, 0), 0.04)        # messy hair
    for sx in (1, -1):
        B('EyeGlow', (0.3 * sx, -0.66, 6.45), (0.28, 0.08, 0.2), GLOW, bev=0.03)
        B('Head', (0.3 * sx, -0.64, 6.6), (0.36, 0.1, 0.08), SKIND, (0, -15 * sx, 0), 0)
        B('Head', (0.3 * sx, -0.64, 6.28), (0.3, 0.06, 0.06), SKIND, bev=0)            # dark under-eyes
    B('Head', (0, -0.68, 6.2), (0.16, 0.12, 0.22), SKIND, bev=0.03)                    # nose
    B('Head', (0, -0.62, 5.98), (0.6, 0.1, 0.1), BLACK, bev=0)                          # upper teeth line
    for x in (-0.18, 0.0, 0.18):
        B('Head', (x, -0.68, 5.93), (0.1, 0.06, 0.1), WHITE, bev=0)
    B('Jaw', (0, -0.3, 5.78), (0.95, 0.75, 0.3), SKIN, bev=0.06)
    for x, h in ((-0.3, 0.45), (0.05, 0.6), (0.3, 0.35)):                               # chin icicles
        b.cyl('Jaw', (x, -0.5, 5.55 - h / 2), 0.07, h, ICE, r2=0.01, segs=5, rot=(180, 0, 0))
    # arms (left one frozen in an ice block)
    for side, sx in (('Left', 1), ('Right', -1)):
        x = 1.35 * sx
        B(side + 'UpperArm', (x, 0, 4.7), (0.75, 0.8, 1.1), RED, bev=0.08)
        B(side + 'LowerArm', (x, 0, 3.6), (0.6, 0.65, 1.1), SKIN, bev=0.08)
        B(side + 'LowerArm', (x, 0, 4.05), (0.7, 0.75, 0.22), RED, (0, 0, 8 * sx), 0)   # torn sleeve
        B(side + 'Hand', (x, -0.05, 2.75), (0.6, 0.6, 0.6), SKIN, bev=0.08)
        for dx in (-0.18, 0, 0.18):
            B(side + 'Hand', (x + dx, -0.12, 2.38), (0.12, 0.14, 0.28), SKIND, bev=0.02)   # fingers
    B('LeftUpperArm', (1.4, 0.05, 5.3), (1.05, 1.05, 0.75), ICE, (10, 0, 15), 0.08)      # ice block
    for p, r in (((1.6, -0.2, 5.75), (10, -25, 0)), ((1.15, 0.3, 5.8), (-15, 20, 0)), ((1.85, 0.25, 5.55), (0, -50, 0))):
        b.cyl('LeftUpperArm', p, 0.13, 0.6, ICE, r2=0.02, segs=5, rot=r)
    B('LeftLowerArm', (1.4, 0, 3.6), (0.8, 0.85, 0.7), ICE, (0, 0, -8), 0.06)
    for x in (-1.2, -1.45):                                                              # icicles on the right arm
        b.cyl('RightLowerArm', (x, 0.1, 3.0), 0.06, 0.45, ICE, r2=0.01, segs=5, rot=(180, 0, 0))
    # legs: ragged trousers, left boot, right bare foot
    for side, sx in (('Left', 1), ('Right', -1)):
        x = 0.55 * sx
        B(side + 'UpperLeg', (x, 0, 2.4), (0.8, 0.85, 1.3), PANTS, bev=0.06)
        B(side + 'LowerLeg', (x, 0, 1.1), (0.72, 0.78, 1.25), PANTS if side == 'Left' else SKIN, bev=0.06)
        B(side + 'Foot', (x, -0.2, 0.22), (0.8, 1.25, 0.44), BROWN if side == 'Left' else SKIN, bev=0.07)
    B('RightLowerLeg', (-0.55, 0, 1.62), (0.82, 0.88, 0.3), PANTS, (0, 0, 10), 0)        # torn trouser leg
    B('RightFoot', (-0.55, -0.85, 0.12), (0.7, 0.06, 0.16), SKIND, bev=0)                 # toes
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
arm, meshes = G.build_rig(NAME, BONES, b, PAL, FOLDER)
G.finish_rig(NAME, arm, meshes, FOLDER, {"EyeGlow": "Neon (cyan)", "ice": "set the ICE colour parts to Ice / Glass in Studio if wanted"})
G.shop_render(meshes, os.path.join(G.RENDERS, "Enemies", "Render_" + NAME + ".png"), yaw=-30)
print("DONE")
