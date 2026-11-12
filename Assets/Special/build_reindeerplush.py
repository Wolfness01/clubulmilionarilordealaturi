# SM_Toy_Special_ReindeerPlush: chubby sitting reindeer plush, felt antlers, dark nose (no red nose: IP rule),
# red collar with a gold jingle bell. Special rarity (Santa event). Uses Assets/_Shared/toy_lib.py, faces -Y.
NAME = "SM_Toy_Special_ReindeerPlush"
COLLECTION = "Toy_ReindeerPlush"
SMOOTH = ("Fur", "Belly", "Nose", "Bell", "Eyes", "Hoof")
COLORS = {
    "Fur":    (150, 92, 52),
    "Belly":  (222, 190, 145),
    "Antler": (228, 205, 150),
    "Nose":   (40, 30, 28),
    "Eyes":   (22, 20, 24),
    "Collar": (200, 28, 40),
    "Bell":   (255, 200, 50),
    "Hoof":   (70, 45, 30),
}
NEON = ()
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
from mathutils import Vector as _V


def seg(part, a, b, r, segs=8):
    a, b = _V(a), _V(b)
    d = b - a
    rot = _V((0, 0, 1)).rotation_difference(d.normalized()).to_euler()
    cyl(part, tuple((a + b) / 2), r, d.length + r, rot=tuple(math.degrees(x) for x in rot), segs=segs)


blob("Fur", (0, 0.1, 1.0), (0.85, 0.78, 0.95))                     # body
blob("Belly", (0, -0.42, 0.95), (0.6, 0.42, 0.7))                  # tummy patch
blob("Fur", (0, -0.15, 2.15), (0.62, 0.58, 0.58))                  # head
blob("Belly", (0, -0.68, 2.0), (0.36, 0.3, 0.27))                  # muzzle
blob("Nose", (0, -0.95, 2.08), (0.15, 0.11, 0.12), subdiv=2)       # dark nose
for sx in (1, -1):
    blob("Eyes", (0.24 * sx, -0.62, 2.3), (0.08, 0.05, 0.1), subdiv=2)
    blob("Fur", (0.64 * sx, -0.1, 2.35), (0.3, 0.1, 0.15), rot=(0, 20 * sx, 0), subdiv=2)     # ears
    blob("Belly", (0.62 * sx, -0.17, 2.35), (0.19, 0.04, 0.09), rot=(0, 20 * sx, 0), subdiv=1)
    # felt antlers
    seg("Antler", (0.25 * sx, -0.05, 2.62), (0.55 * sx, 0.05, 3.15), 0.09)
    seg("Antler", (0.55 * sx, 0.05, 3.15), (0.88 * sx, 0.15, 3.5), 0.08)
    seg("Antler", (0.47 * sx, 0.02, 3.02), (0.36 * sx, -0.22, 3.36), 0.07)
    seg("Antler", (0.74 * sx, 0.1, 3.36), (0.66 * sx, -0.1, 3.66), 0.06)
    blob("Antler", (0.55 * sx, 0.05, 3.15), (0.1, 0.1, 0.1), subdiv=1)
    # front legs + hooves, back feet stuck out (sitting)
    blob("Fur", (0.35 * sx, -0.58, 0.45), (0.24, 0.24, 0.42), subdiv=2)
    blob("Hoof", (0.35 * sx, -0.66, 0.08), (0.22, 0.22, 0.1), subdiv=2)
    blob("Fur", (0.6 * sx, -0.45, 0.24), (0.3, 0.42, 0.24), subdiv=2)
    blob("Hoof", (0.6 * sx, -0.86, 0.25), (0.2, 0.06, 0.17), subdiv=2)
torus("Collar", (0, -0.12, 1.7), 0.52, 0.08, rot=(12, 0, 0), seg=16, ring=5)
blob("Bell", (0, -0.66, 1.55), (0.15, 0.15, 0.15), subdiv=2)
blob("Belly", (0, 0.86, 0.9), (0.2, 0.15, 0.22), subdiv=2)         # tail
finalize()
