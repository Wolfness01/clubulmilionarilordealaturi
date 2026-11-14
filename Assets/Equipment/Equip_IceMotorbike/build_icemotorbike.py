# Ice Motorbike (Steal a Present!, 2026-11-14). Frosted motorbike with spiked wheels. Rider sits astride, feet on
# the pegs, hands on the bars. Faces Blender -Y.
# Run: blender --background --factory-startup --python build_icemotorbike.py
# Meshes: SM_Equip_IceMotorbike         frame, tank, seat, bars, fenders, exhaust, ice crystals
#         SM_Equip_IceMotorbike_WheelF  front wheel (spins around X at its centre)
#         SM_Equip_IceMotorbike_WheelB  rear wheel
#         SM_Equip_IceMotorbike_Glow    headlight + ice crystals glow: Neon in Studio
import sys, os
sys.path.insert(0, r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared")
import bpy, math
import gear_lib as G

ITEM = "IceMotorbike"
FOLDER = os.path.dirname(os.path.abspath(__file__))
PAL = [(120, 200, 245), (60, 130, 210), (238, 244, 252), (35, 37, 45), (58, 62, 74), (196, 206, 218),
       (200, 30, 40), (255, 205, 60), (190, 240, 255)]
ICE, ICED, SNOW, TIRE, DARK, STEEL, RED, GOLD, GLOW = range(len(PAL))
WR = 0.85                       # wheel radius
WF, WB = -2.1, 2.0              # wheel centre y
SEAT_TOP = 2.2
PEG_Z = 1.0
GRIP = (0.85, -1.35, 2.85)


def wheel(b, o, y):
    b.cyl(o, (0, y, WR), WR, 0.42, TIRE, axis='X', segs=14)
    b.cyl(o, (0, y, WR), WR * 0.62, 0.46, ICED, axis='X', segs=10)
    b.cyl(o, (0, y, WR), 0.16, 0.5, STEEL, axis='X', segs=8)
    for k in range(5):                                                  # spokes
        a = k * math.pi * 2 / 5
        b.strut(o, (0, y, WR), (0, y + math.cos(a) * WR * 0.6, WR + math.sin(a) * WR * 0.6), 0.08, SNOW)
    for k in range(12):                                                 # ice spikes on the tread
        a = k * math.pi * 2 / 12
        p0 = (0, y + math.cos(a) * WR, WR + math.sin(a) * WR)
        p1 = (0, y + math.cos(a) * (WR + 0.16), WR + math.sin(a) * (WR + 0.16))
        b.strut(o, p0, p1, 0.12, ICE)


def build():
    b = G.Builder(PAL)
    O, GL = "SM_Equip_IceMotorbike", "SM_Equip_IceMotorbike_Glow"
    wheel(b, "SM_Equip_IceMotorbike_WheelF", WF)
    wheel(b, "SM_Equip_IceMotorbike_WheelB", WB)
    # frame + forks
    for sx in (1, -1):
        b.strut(O, (0.3 * sx, WF, WR), (0.28 * sx, -1.45, 2.45), 0.14, STEEL)          # front fork
        b.strut(O, (0.3 * sx, WB, WR), (0.25 * sx, 0.6, 1.55), 0.16, DARK)             # swing arm
    b.strut(O, (0, -1.45, 2.3), (0, 0.4, 1.45), 0.36, DARK)                            # main frame
    b.box(O, (0, -0.2, 1.05), (0.75, 1.5, 0.75), DARK, bev=0.12)                      # engine block
    b.box(O, (0, -0.2, 1.05), (0.82, 0.9, 0.3), STEEL, bev=0.05)
    # fuel tank (frosted ice blue, snow cap)
    b.profile(O, [(-1.45, 1.75), (-0.2, 1.65), (0.1, 2.0), (-0.3, 2.45), (-1.2, 2.5), (-1.55, 2.2)], -0.45, 0.45, ICE)
    b.box(O, (0, -0.75, 2.5), (0.6, 0.85, 0.1), SNOW, bev=0.04)
    b.box(O, (0.46, -0.75, 2.05), (0.02, 0.6, 0.4), GOLD, bev=0)                      # gold snowflake badge
    b.box(O, (-0.46, -0.75, 2.05), (0.02, 0.6, 0.4), GOLD, bev=0)
    # seat
    b.box(O, (0, 0.85, SEAT_TOP - 0.13), (0.7, 1.6, 0.26), RED, bev=0.1)
    b.box(O, (0, 0.85, SEAT_TOP - 0.27), (0.75, 1.65, 0.06), SNOW, bev=0)
    b.box(O, (0, 1.65, SEAT_TOP + 0.05), (0.62, 0.2, 0.32), RED, (20, 0, 0), 0.06)
    b.box(O, (0, 1.7, 1.65), (0.7, 0.7, 0.5), ICED, bev=0.1)                          # tail
    # fenders
    b.profile(O, [(WF - 0.9, WR + 0.4), (WF - 0.35, WR + 1.0), (WF + 0.45, WR + 0.98), (WF + 0.75, WR + 0.6),
                  (WF + 0.65, WR + 0.55), (WF + 0.35, WR + 0.86), (WF - 0.3, WR + 0.88), (WF - 0.8, WR + 0.33)],
              -0.3, 0.3, ICE)
    b.profile(O, [(WB - 0.3, WR + 0.98), (WB + 0.45, WR + 0.95), (WB + 1.0, WR + 0.3), (WB + 0.9, WR + 0.25),
                  (WB + 0.35, WR + 0.83), (WB - 0.3, WR + 0.86)], -0.3, 0.3, ICE)
    # handlebar + headlight
    b.strut(O, (0, -1.5, 2.4), (0, GRIP[1], GRIP[2] - 0.05), 0.12, STEEL)
    b.cyl(O, (0, GRIP[1], GRIP[2]), 0.06, 2 * GRIP[0] - 0.2, STEEL, axis='X', segs=8)
    for sx in (1, -1):
        b.cyl(O, (GRIP[0] * sx, GRIP[1], GRIP[2]), 0.09, 0.36, TIRE, axis='X', segs=8)
    b.box(O, (0, -1.75, 2.4), (0.7, 0.4, 0.55), ICE, (-15, 0, 0), 0.1)                # headlight cowl
    b.box(O, (0, -1.92, 2.95), (0.62, 0.06, 0.5), SNOW, (-25, 0, 0), 0)                # small windscreen
    b.cyl(GL, (0, -1.97, 2.38), 0.2, 0.06, GLOW, axis='Y', segs=10)                   # headlight
    b.box(GL, (0, 2.06, 1.72), (0.4, 0.04, 0.12), RED, bev=0)                         # taillight
    # pegs + exhaust
    for sx in (1, -1):
        b.cyl(O, (0.55 * sx, 0.15, PEG_Z), 0.07, 0.4, STEEL, axis='X', segs=6)
    b.tube(O, (-0.45, -0.2, 0.75), (-0.45, 2.0, 1.15), 0.13, STEEL, segs=8)
    b.cyl(O, (-0.45, 2.1, 1.17), 0.17, 0.25, DARK, axis='Y', segs=8)
    # ice crystals sticking out of the tank and tail (glow)
    for p, s, r in (((0.25, -1.1, 2.62), 0.5, (15, -20, 0)), ((-0.2, -0.5, 2.6), 0.4, (-10, 15, 0)),
                    ((0.2, 1.75, 2.0), 0.45, (20, 25, 0)), ((-0.25, 1.85, 1.95), 0.35, (-15, -20, 0))):
        b.cyl(GL, p, 0.1, s, GLOW, r2=0.01, segs=6, rot=r)
    return b


bpy.ops.wm.read_homefile(use_empty=True)
b = build()
hinges = {"WheelF": (0, WF, WR), "WheelB": (0, WB, WR)}
meta = {"kind": "Mount, rider sits astride", "seat_top_z": SEAT_TOP, "rider_hips_y": 0.8, "pegs_z": PEG_Z,
        "pegs_x": 0.55, "grips_blender": [[GRIP[0], GRIP[1], GRIP[2]], [-GRIP[0], GRIP[1], GRIP[2]]],
        "wheels": "spin around Studio X at the hinge points", "glow": "SM_Equip_IceMotorbike_Glow: Neon"}
objs = G.finish_static(b, ITEM, FOLDER, "SM_Equip_" + ITEM, meta, hinges)
G.shop_render(objs, os.path.join(G.RENDERS, "Equipment", "Render_" + ITEM + ".png"))
print("DONE")
