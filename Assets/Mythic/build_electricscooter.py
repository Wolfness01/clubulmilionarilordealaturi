# SM_Toy_Mythic_ElectricScooter: toy electric kick scooter on its kickstand (toy #48, Mythic).
# Uses Assets/_Shared/toy_lib.py. Front wheel points Blender -Y.
NAME = "SM_Toy_Mythic_ElectricScooter"
COLLECTION = "Toy_ElectricScooter"
COLORS = {
    "Frame":  (30, 200, 190),    # teal frame
    "Deck":   (35, 35, 42),      # grip deck, grips, tyres
    "Metal":  (195, 200, 210),   # stem, forks
    "Wheels": (255, 120, 30),    # orange hubs
    "Light":  (255, 245, 180),   # headlight
    "Glow":   (60, 230, 255),    # LED strip + display
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

R = 0.42
for y in (-1.25, 1.25):
    cyl("Deck", (0, y, R), R, 0.28, axis='X', segs=18)                      # tyres
    cyl("Wheels", (0, y, R), 0.24, 0.3, axis='X', segs=12)                  # hubs
box("Frame", (0, 0.1, 0.62), (0.62, 2.0, 0.22), bev=0.08)                   # deck body
box("Deck", (0, 0.1, 0.75), (0.56, 1.85, 0.04), bev=0)                      # grip tape
for sx in (1, -1):
    box("Glow", (0.32 * sx, 0.1, 0.6), (0.02, 1.7, 0.05), bev=0)            # LED strips
box("Frame", (0, 1.1, 0.62), (0.4, 0.5, 0.18), (-20, 0, 0), bev=0.05)       # rear fender
box("Frame", (0, 1.25, 0.95), (0.34, 0.6, 0.06), (-10, 0, 0), bev=0.02)
# steering stem leaning back slightly, forks to the front wheel
cyl("Metal", (0, -1.12, 1.75), 0.08, 2.6, rot=(8, 0, 0), segs=10)
for sx in (1, -1):
    box("Metal", (0.16 * sx, -1.22, 0.6), (0.05, 0.08, 0.5), bev=0)          # forks
box("Frame", (0, -1.0, 0.75), (0.4, 0.45, 0.22), (-35, 0, 0), bev=0.05)     # neck joining deck and stem
box("Metal", (0, -0.94, 3.05), (1.25, 0.1, 0.1), bev=0.02)                  # handlebar
for sx in (1, -1):
    cyl("Deck", (0.55 * sx, -0.94, 3.05), 0.08, 0.35, axis='X', segs=10)     # grips
box("Deck", (0, -0.98, 2.92), (0.3, 0.18, 0.14), bev=0.03)                  # display housing
box("Glow", (0, -1.08, 2.94), (0.22, 0.02, 0.08), bev=0)                    # display
blob("Light", (0, -1.2, 2.55), (0.12, 0.06, 0.12), subdiv=2)                # headlight
box("Metal", (0.2, 0.4, 0.3), (0.05, 0.05, 0.5), (0, 20, 0), bev=0)         # kickstand
finalize()
