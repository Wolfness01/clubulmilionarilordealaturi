# SM_Toy_Mythic_PirateShip: toy pirate ship: black skull sails, Jolly Roger, crow's nest, rigging, cannons,
# anchor and a treasure chest on deck (toy #51, Mythic). Uses Assets/_Shared/toy_lib.py. Bow points Blender -Y.
NAME = "SM_Toy_Mythic_PirateShip"
COLLECTION = "Toy_PirateShip"
SCALE = 0.92
COLORS = {
    "Hull":   (95, 58, 32),      # dark wood hull
    "Deck":   (175, 125, 75),    # light wood deck, masts, crow's nest
    "Trim":   (225, 175, 50),    # gold trim, chest fittings, coins
    "Sails":  (30, 30, 35),      # black sails + flag
    "Skull":  (245, 245, 240),   # skull & crossbones
    "Iron":   (55, 55, 62),      # cannons, anchor, portholes
    "Rope":   (200, 175, 130),   # rigging
    "Chest":  (130, 60, 35),     # treasure chest wood
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

def bar(part, p, q, w):
    """Thin rope/stick from point p to q."""
    L = _m.dist(p, q)
    mid = tuple((p[i] + q[i]) / 2 for i in range(3))
    yaw = _m.degrees(_m.atan2(q[1] - p[1], q[0] - p[0]))
    pitch = _m.degrees(_m.atan2(q[2] - p[2], _m.hypot(q[0] - p[0], q[1] - p[1])))
    box(part, mid, (L, w, w), (0, -pitch, yaw), bev=0)

def skull(c, s, rx=8):
    """Skull & crossbones facing -Y at centre c, size s."""
    x, y, z = c
    blob("Skull", (x, y, z + 0.06 * s), (0.17 * s, 0.03, 0.17 * s), (rx, 0, 0), subdiv=1)
    box("Skull", (x, y, z - 0.1 * s), (0.18 * s, 0.03, 0.1 * s), (rx, 0, 0), bev=0)            # jaw
    for sx in (1, -1):
        box("Sails", (x + 0.07 * s * sx, y - 0.02, z + 0.06 * s), (0.07 * s, 0.03, 0.07 * s), (rx, 0, 0), bev=0)   # eye holes
        box("Skull", (x, y + 0.01, z - 0.15 * s), (0.6 * s, 0.03, 0.06 * s), (rx, 45 * sx, 0), bev=0)              # crossbones

# hull: body + pointed bow + raised stern castle
box("Hull", (0, 0.3, 0.55), (1.4, 2.5, 0.9), bev=0.12)
box("Hull", (0, -1.05, 0.62), (1.0, 1.0, 0.85), (0, 0, 45), bev=0.1)
box("Hull", (0, 1.35, 1.2), (1.4, 0.75, 0.55), bev=0.08)
box("Trim", (0, 0.3, 1.02), (1.44, 2.5, 0.06), bev=0)
box("Trim", (0, 1.35, 1.5), (1.44, 0.77, 0.06), bev=0)
box("Trim", (0, 1.73, 1.2), (1.0, 0.03, 0.3), bev=0)                       # stern window band
box("Deck", (0, 0.2, 1.0), (1.25, 2.3, 0.05), bev=0)
# three cannons a side
for y in (-0.55, 0.05, 0.65):
    for sx in (1, -1):
        cyl("Iron", (0.72 * sx, y, 0.68), 0.12, 0.06, axis='X', segs=10)  # gun port
        cyl("Iron", (0.85 * sx, y, 0.68), 0.075, 0.35, axis='X', segs=8, r2=0.09)
cyl("Deck", (0, -1.6, 1.0), 0.05, 1.0, rot=(65, 0, 0), segs=8)            # bowsprit
# anchor hanging on the bow
cyl("Iron", (0.55, -1.15, 0.75), 0.03, 0.5, segs=6)
torus("Iron", (0.55, -1.15, 0.45), 0.15, 0.035, rot=(0, 90, 0), seg=10, ring=3)
# masts, black sails with skulls, yards
for y, h in ((-0.35, 3.0), (0.65, 2.6)):
    cyl("Deck", (0, y, 1.0 + h / 2), 0.07, h, segs=8)
    zc = 1.0 + h * 0.6
    box("Sails", (0, y - 0.05, zc), (1.3, 0.05, h * 0.5), (8, 0, 0), bev=0.02)
    for x in (-0.55, -0.2, 0.25):                                          # tattered bottom edge
        box("Sails", (x, y - 0.03, zc - h * 0.27), (0.18, 0.05, 0.12), (8, 0, 25), bev=0)
    skull((0, y - 0.09, zc + 0.02), 1.5 if h > 2.8 else 1.2)
    box("Deck", (0, y, 1.0 + h * 0.88), (1.45, 0.07, 0.07), bev=0)        # top yard
    box("Deck", (0, y, 1.0 + h * 0.33), (1.4, 0.07, 0.07), bev=0)         # bottom yard
# crow's nest on the main mast
cyl("Deck", (0, -0.35, 3.75), 0.28, 0.25, segs=12)
torus("Trim", (0, -0.35, 3.88), 0.28, 0.03, seg=12, ring=3)
# Jolly Roger at the top
cyl("Deck", (0, -0.35, 4.15), 0.03, 0.5, segs=6)
box("Sails", (0, -0.12, 4.25), (0.04, 0.45, 0.32), bev=0)
skull((0.03, -0.12, 4.25), 0.6, rx=0)
# rigging ropes from the masts down to the rails
for y, top in ((-0.35, 3.7), (0.65, 3.4)):
    for sx in (1, -1):
        for dy in (-0.45, 0.4):
            bar("Rope", (0, y, top), (0.68 * sx, y + dy, 1.05), 0.025)
# treasure chest on deck, lid open, gold inside
box("Chest", (0.0, 0.2, 1.2), (0.55, 0.38, 0.32), bev=0.03)
box("Trim", (0.0, 0.2, 1.2), (0.57, 0.4, 0.05), bev=0)
blob("Trim", (0.0, 0.2, 1.38), (0.24, 0.16, 0.08), subdiv=1)              # gold coins heap
box("Chest", (0.0, 0.42, 1.48), (0.55, 0.06, 0.38), (-25, 0, 0), bev=0.03)   # open lid
finalize()
