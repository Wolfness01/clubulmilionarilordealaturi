# SM_Toy_Secret_Motorcycle: chunky toy sport motorcycle on its kickstand (toy #67 "Toy Motorcycle", Secret).
# Generic, no brand. Uses Assets/_Shared/toy_lib.py. Front wheel points Blender -Y.
NAME = "SM_Toy_Secret_Motorcycle"
COLLECTION = "Toy_Motorcycle"
COLORS = {
    "Body":   (215, 35, 40),     # red fairing + tank
    "Black":  (35, 35, 40),      # tyres, seat, frame
    "Chrome": (200, 205, 215),   # forks, exhaust, rims
    "Light":  (255, 240, 170),   # headlight
    "Glass":  (110, 190, 240),   # windscreen
    "Stripe": (245, 245, 245),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

R = 0.5
for y in (-1.15, 1.1):
    cyl("Black", (0, y, R), R, 0.32, axis='X', segs=18)                    # tyres
    cyl("Chrome", (0, y, R), 0.3, 0.34, axis='X', segs=12)                 # rims
    cyl("Black", (0, y, R), 0.1, 0.36, axis='X', segs=8)                   # hubs
box("Black", (0, 0.0, 0.85), (0.3, 1.9, 0.25), bev=0.05)                   # frame spine
box("Chrome", (0, 0.05, 0.6), (0.4, 0.6, 0.45), bev=0.08)                  # engine block
box("Body", (0, -0.25, 1.25), (0.55, 0.85, 0.45), bev=0.15)                # fuel tank
box("Stripe", (0, -0.25, 1.48), (0.2, 0.86, 0.02), bev=0)
box("Black", (0, 0.5, 1.2), (0.45, 0.85, 0.15), (-5, 0, 0), bev=0.06)      # seat
box("Body", (0, 0.95, 1.2), (0.4, 0.55, 0.3), (-15, 0, 0), bev=0.08)       # tail
box("Body", (0, -0.85, 1.3), (0.6, 0.45, 0.7), (25, 0, 0), bev=0.12)       # front fairing
box("Glass", (0, -0.85, 1.75), (0.45, 0.06, 0.35), (25, 0, 0), bev=0)     # windscreen
blob("Light", (0, -1.12, 1.3), (0.15, 0.06, 0.12), subdiv=2)              # headlight
for sx in (1, -1):
    box("Chrome", (0.13 * sx, -1.05, 0.85), (0.06, 0.06, 0.85), (-20, 0, 0), bev=0)   # forks
    cyl("Black", (0.35 * sx, -0.65, 1.65), 0.05, 0.3, axis='X', segs=8)   # handlebar grips
cyl("Chrome", (0.27, 0.65, 0.6), 0.1, 1.1, axis='Y', segs=10, r2=0.12)    # exhaust
box("Chrome", (0, -0.65, 1.65), (0.5, 0.05, 0.05), bev=0)                  # handlebar
box("Chrome", (-0.22, 0.2, 0.25), (0.04, 0.04, 0.5), (0, 25, 0), bev=0)    # kickstand
finalize()
