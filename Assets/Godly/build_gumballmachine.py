# SM_Toy_Godly_GumballMachine: classic gumball machine with a glass globe full of gumballs (toy #61, Godly).
# Uses Assets/_Shared/toy_lib.py. Coin mechanism faces Blender -Y.
NAME = "SM_Toy_Godly_GumballMachine"
COLLECTION = "Toy_GumballMachine"
SMOOTH = ("Globe", "GumRed", "GumBlue", "GumYellow", "GumGreen", "GumPink")
COLORS = {
    "Body":      (210, 35, 40),    # red base + lid
    "Metal":     (200, 205, 215),  # coin mechanism, chute
    "Globe":     (200, 230, 250),  # glass globe (Glass + transparency in Studio)
    "GumRed":    (230, 50, 50),
    "GumBlue":   (50, 120, 230),
    "GumYellow": (255, 215, 40),
    "GumGreen":  (70, 190, 80),
    "GumPink":   (245, 120, 180),
}
GUMS = ["GumRed", "GumBlue", "GumYellow", "GumGreen", "GumPink"]
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m, random as _r

rng = _r.Random(61)
cyl("Body", (0, 0, 0.12), 0.8, 0.24, segs=20)                         # foot
cyl("Body", (0, 0, 0.75), 0.45, 1.05, r2=0.6, segs=18)                 # pedestal
cyl("Body", (0, 0, 1.38), 0.75, 0.25, segs=20)                         # globe seat
box("Metal", (0, -0.62, 0.95), (0.5, 0.12, 0.55), bev=0.04)            # coin mechanism
cyl("Metal", (0, -0.7, 1.0), 0.16, 0.08, axis='Y', segs=12)            # turn knob
box("Body", (0, -0.7, 1.0), (0.3, 0.05, 0.06), bev=0)
box("Metal", (0, -0.62, 0.5), (0.3, 0.18, 0.18), bev=0.03)             # chute
blob("Globe", (0, 0, 2.3), (0.82, 0.82, 0.82), subdiv=3)                # glass globe
cyl("Body", (0, 0, 3.12), 0.45, 0.2, segs=18)                          # lid
blob("Body", (0, 0, 3.25), (0.16, 0.16, 0.12), subdiv=2)               # lid knob
# gumballs filling the lower 2/3 of the globe
for k in range(26):
    a = rng.uniform(0, 2 * _m.pi)
    r = rng.uniform(0, 0.55)
    z = rng.uniform(1.65, 2.55)
    lim = _m.sqrt(max(0.0, 0.6 ** 2 - (z - 2.3) ** 2))
    r = min(r, lim)
    blob(GUMS[k % 5], (r * _m.cos(a), r * _m.sin(a), z), (0.17, 0.17, 0.17), subdiv=1)
blob("GumBlue", (0, -0.75, 0.42), (0.12, 0.12, 0.12), subdiv=1)        # one gumball in the chute
finalize()
