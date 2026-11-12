# SM_Toy_Celestial_AxolotlPlush: pink axolotl plush with feathery gills, smiling, head raised (toy #87, Celestial).
# Uses Assets/_Shared/toy_lib.py. Faces Blender -Y.
NAME = "SM_Toy_Celestial_AxolotlPlush"
COLLECTION = "Toy_AxolotlPlush"
SCALE = 0.88     # keeps head-to-tail inside the 3.7-stud pad
SMOOTH = ("Body", "Belly", "Gills")
COLORS = {
    "Body":   (250, 160, 190),   # axolotl pink
    "Belly":  (255, 215, 225),   # lighter belly + tail fin
    "Gills":  (230, 70, 130),    # deep pink gills
    "Eyes":   (25, 22, 28),
    "Cheeks": (255, 120, 150),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

blob("Body", (0, 0.35, 0.6), (0.85, 1.15, 0.6))                            # body
blob("Belly", (0, 0.25, 0.32), (0.7, 0.95, 0.3), subdiv=2)
blob("Body", (0, -0.95, 1.1), (0.9, 0.75, 0.68))                           # big head, raised
blob("Belly", (0, 1.55, 0.6), (0.18, 0.9, 0.4), (25, 0, 0), subdiv=2)      # tail fin
blob("Body", (0, 1.4, 0.58), (0.3, 0.6, 0.28), (20, 0, 0), subdiv=2)       # tail
for sx in (1, -1):
    # three feathery gills per side fanning out
    for k, ang in enumerate((-35, 0, 35)):
        a = _m.radians(ang)
        bx, bz = 0.82 * sx, 1.25 + 0.35 * _m.sin(a)
        for j in range(3):
            d = 0.18 + 0.2 * j
            blob("Gills", (bx + sx * d * _m.cos(a), -0.8, bz + d * _m.sin(a) * 0.9), (0.13 - 0.02 * j, 0.09, 0.11 - 0.02 * j), subdiv=1)
    blob("Eyes", (0.42 * sx, -1.6, 1.3), (0.08, 0.05, 0.1), subdiv=2)
    blob("Cheeks", (0.55 * sx, -1.48, 1.05), (0.13, 0.05, 0.08), subdiv=1)
    for y in (-0.35, 0.85):
        blob("Body", (0.75 * sx, y, 0.2), (0.22, 0.18, 0.18), subdiv=2)    # stubby legs
box("Eyes", (0, -1.66, 1.0), (0.3, 0.04, 0.04), bev=0)                     # smile
for sx in (1, -1):
    box("Eyes", (0.17 * sx, -1.65, 1.04), (0.06, 0.04, 0.04), (0, -40 * sx, 0), bev=0)   # smile corners
finalize()
