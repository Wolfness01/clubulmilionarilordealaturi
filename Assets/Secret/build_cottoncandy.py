# SM_Toy_Secret_CottonCandy: cotton candy machine cart with a striped canopy and a big pink cloud on a cone
# (toy #73 "Cotton Candy Machine", Secret). Uses Assets/_Shared/toy_lib.py. Front faces Blender -Y.
NAME = "SM_Toy_Secret_CottonCandy"
COLLECTION = "Toy_CottonCandy"
SMOOTH = ("Candy", "CandyBlue")
COLORS = {
    "Cart":     (90, 190, 220),   # light blue cart
    "Stripe":   (245, 245, 245),  # white canopy stripes
    "Canopy":   (245, 110, 180),  # pink canopy stripes
    "Metal":    (200, 205, 215),  # spinner bowl, poles
    "Candy":    (255, 170, 210),  # pink cotton candy
    "CandyBlue": (170, 210, 255), # blue cotton candy
    "Cone":     (245, 235, 210),  # paper cone
    "Wheels":   (40, 40, 48),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

for sx in (1, -1):
    cyl("Wheels", (1.0 * sx, 0.3, 0.3), 0.3, 0.12, axis='X', segs=14)     # cart wheels
box("Cart", (0, 0, 0.95), (2.0, 1.4, 1.0), bev=0.08)                       # cart body
for k in range(5):
    box("Stripe", (-0.8 + 0.4 * k, -0.71, 0.95), (0.18, 0.02, 0.9), bev=0) # front stripes
box("Metal", (0, -0.2, 1.47), (2.05, 1.45, 0.06), bev=0)                   # counter top
cyl("Metal", (0.25, 0.05, 1.7), 0.55, 0.4, segs=18, r2=0.65)               # spinner bowl
blob("Candy", (0.25, 0.05, 1.92), (0.55, 0.55, 0.22), subdiv=2)            # floss inside the bowl
for sx in (1, -1):
    cyl("Metal", (0.9 * sx, 0.55, 2.4), 0.04, 1.85, segs=8)                # canopy poles
# striped canopy (alternating pink/white wedges)
N = 10
# canopy as a shallow cone made of wedge boxes
for k in range(N):
    a = 2 * _m.pi * (k + 0.5) / N
    part = "Canopy" if k % 2 == 0 else "Stripe"
    box(part, (0.6 * _m.cos(a), 0.55 + 0.6 * _m.sin(a), 3.5), (1.25, 0.42, 0.06), (0, 20, _m.degrees(a)), bev=0)
blob("Canopy", (0, 0.55, 3.72), (0.15, 0.15, 0.15), subdiv=1)              # canopy top knob
# finished cotton candy on a cone in a holder at the front
cyl("Cone", (-0.6, -0.4, 1.95), 0.03, 0.9, r2=0.12, segs=10)
blob("Candy", (-0.6, -0.4, 2.65), (0.42, 0.42, 0.42), subdiv=2)
cyl("Cone", (-0.15, -0.45, 1.85), 0.03, 0.7, r2=0.1, segs=10)
blob("CandyBlue", (-0.15, -0.45, 2.35), (0.3, 0.3, 0.3), subdiv=2)
finalize()
