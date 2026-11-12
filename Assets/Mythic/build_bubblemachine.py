# SM_Toy_Mythic_BubbleMachine: toy bubble machine blowing a cloud of bubbles (toy #52, Mythic).
# Uses Assets/_Shared/toy_lib.py. Bubbles float out toward Blender -Y and up.
NAME = "SM_Toy_Mythic_BubbleMachine"
COLLECTION = "Toy_BubbleMachine"
SMOOTH = ("Bubbles",)
COLORS = {
    "Body":    (150, 80, 220),   # purple machine
    "Accent":  (255, 205, 40),   # yellow fan cover, handle
    "Dark":    (40, 40, 48),     # fan, wand wheel
    "Liquid":  (120, 220, 240),  # bubble solution tank
    "Bubbles": (200, 235, 255),  # bubbles (Glass + transparency in Studio)
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

box("Body", (0, 0.45, 0.6), (1.5, 1.3, 1.2), bev=0.2)                     # machine
box("Liquid", (0, 0.45, 0.32), (1.3, 1.1, 0.5), bev=0.08)                 # solution tray window band
cyl("Accent", (0, -0.25, 0.75), 0.55, 0.12, axis='Y', segs=18)            # fan cover ring
cyl("Dark", (0, -0.22, 0.75), 0.48, 0.06, axis='Y', segs=18)
for a in range(0, 180, 45):
    box("Accent", (0, -0.3, 0.75), (0.9, 0.03, 0.06), (0, a, 0), bev=0)  # fan guard bars
box("Accent", (0, 0.45, 1.35), (0.9, 0.18, 0.18), bev=0.05)               # carry handle
for sx in (1, -1):
    box("Accent", (0.4 * sx, 0.45, 1.25), (0.12, 0.15, 0.2), bev=0)
# bubbles drifting out and up, getting bigger
for (x, y, z, r) in ((0.0, -0.75, 1.0, 0.18), (0.3, -1.0, 1.35, 0.22), (-0.35, -1.05, 1.55, 0.25), (0.15, -1.3, 1.9, 0.28),
                     (-0.2, -1.2, 2.3, 0.3), (0.45, -1.35, 2.55, 0.22), (-0.45, -0.9, 2.75, 0.24), (0.1, -1.0, 3.1, 0.32),
                     (0.5, -0.75, 3.45, 0.2), (-0.3, -1.25, 3.5, 0.18)):
    blob("Bubbles", (x, y, z), (r, r, r), subdiv=2)
# little posts holding the bubble cloud to the machine (so it's one solid toy)
cyl("Liquid", (0, -0.75, 0.95), 0.03, 0.3, segs=6)
finalize()
