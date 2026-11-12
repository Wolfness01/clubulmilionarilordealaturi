# SM_Toy_Mythic_SniperRifle: foam toy sniper rifle resting on its own unfolded bipod and stock, no display
# stand (toy #57, Mythic). Toy colours + orange safety tip so it reads as a toy.
# Uses Assets/_Shared/toy_lib.py. Barrel points Blender -Y.
NAME = "SM_Toy_Mythic_SniperRifle"
COLLECTION = "Toy_SniperRifle"
SCALE = 0.92     # keeps tip-to-stock inside the 3.7-stud pad
COLORS = {
    "Body":   (40, 180, 200),    # teal foam body
    "Accent": (255, 205, 40),    # yellow stock + grips
    "Dark":   (40, 40, 48),      # scope, rail, trigger, bipod
    "Lens":   (90, 200, 255),    # scope lens
    "Tip":    (255, 110, 30),    # orange safety tip
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

Z = 0.95                                                                   # barrel height above the pad
box("Body", (0, 0.0, Z), (0.34, 1.9, 0.4), bev=0.08)                       # receiver
cyl("Body", (0, -1.35, Z + 0.05), 0.1, 1.2, axis='Y', segs=10)            # barrel
cyl("Tip", (0, -2.0, Z + 0.05), 0.13, 0.18, axis='Y', segs=10)            # orange safety tip
box("Accent", (0, 1.35, Z - 0.05), (0.3, 0.9, 0.45), (-6, 0, 0), bev=0.1) # stock
box("Accent", (0, 1.6, Z - 0.35), (0.28, 0.4, 0.42), bev=0.08)            # stock butt reaching down
box("Dark", (0, 1.7, (Z - 0.56) / 2), (0.1, 0.1, Z - 0.56), bev=0)        # rear monopod to the pad
box("Accent", (0, 0.45, Z - 0.42), (0.24, 0.25, 0.5), (15, 0, 0), bev=0.06)   # pistol grip
box("Dark", (0, 0.2, Z - 0.3), (0.06, 0.08, 0.2), bev=0)                   # trigger
box("Dark", (0, 0.0, Z + 0.25), (0.14, 1.4, 0.06), bev=0)                  # rail
cyl("Dark", (0, -0.05, Z + 0.47), 0.14, 0.95, axis='Y', segs=12)          # scope
cyl("Dark", (0, -0.55, Z + 0.47), 0.19, 0.16, axis='Y', segs=12)
cyl("Lens", (0, -0.64, Z + 0.47), 0.15, 0.02, axis='Y', segs=12)
for y in (-0.25, 0.15):
    box("Dark", (0, y, Z + 0.33), (0.12, 0.1, 0.18), bev=0)                # scope mounts
# bipod unfolded down to the pad, legs splayed
box("Dark", (0, -0.9, Z - 0.22), (0.2, 0.14, 0.12), bev=0)                # bipod clamp
for sx in (1, -1):
    box("Dark", (0.2 * sx, -0.95, (Z - 0.22) / 2), (0.06, 0.06, Z - 0.1), (0, -22 * sx, 0), bev=0)
    box("Dark", (0.38 * sx, -0.95, 0.03), (0.14, 0.14, 0.06), bev=0)       # feet
finalize()
