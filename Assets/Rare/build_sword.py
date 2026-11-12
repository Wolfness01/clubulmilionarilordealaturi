# SM_Toy_Rare_Sword: toy knight's sword standing upright in a stone display base (toy #26, Rare).
# Uses Assets/_Shared/toy_lib.py. Blade faces Blender -Y.
NAME = "SM_Toy_Rare_Sword"
COLLECTION = "Toy_Sword"
COLORS = {
    "Blade": (205, 215, 230),   # silver plastic blade
    "Edge":  (150, 165, 185),   # darker fuller line
    "Guard": (230, 180, 40),    # yellow-gold crossguard + pommel ring
    "Grip":  (150, 30, 40),     # red grip
    "Gem":   (40, 120, 230),    # blue gem
    "Stone": (115, 115, 125),   # display rock
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

# stone base (a few chunky rocks)
box("Stone", (0, 0, 0.3), (1.6, 1.3, 0.6), (0, 0, 12), bev=0.12)
box("Stone", (0.35, -0.2, 0.62), (0.8, 0.7, 0.35), (8, 0, -15), bev=0.1)
box("Stone", (-0.4, 0.25, 0.58), (0.7, 0.6, 0.3), (-6, 0, 20), bev=0.1)
# blade stuck into the rock, point hidden inside
BW, BT = 0.5, 0.12
box("Blade", (0, 0, 1.75), (BW, BT, 2.3), bev=0.03)
box("Edge", (0, -0.065, 1.85), (0.08, 0.02, 2.0), bev=0)
box("Edge", (0, 0.065, 1.85), (0.08, 0.02, 2.0), bev=0)
# crossguard, grip, pommel
box("Guard", (0, 0, 2.98), (1.35, 0.26, 0.2), bev=0.05)
box("Guard", (0, 0, 2.98), (0.32, 0.3, 0.3), (0, 45, 0), bev=0.03)
cyl("Grip", (0, 0, 3.38), 0.12, 0.62, segs=10)
for z in (3.18, 3.38, 3.58):
    cyl("Guard", (0, 0, z), 0.135, 0.05, segs=10)                       # grip bands
blob("Guard", (0, 0, 3.8), (0.2, 0.2, 0.2), subdiv=2)                   # pommel
blob("Gem", (0, -0.19, 2.98), (0.11, 0.06, 0.11), subdiv=2)             # gem in the guard
blob("Gem", (0, -0.16, 3.8), (0.08, 0.05, 0.08), subdiv=2)              # gem in the pommel
finalize()
