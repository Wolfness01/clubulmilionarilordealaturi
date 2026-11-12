# SM_Toy_Ancient_PopIt: big round rainbow bubble-popper standing upright on little feet (toy #91 "Pop It", Ancient).
# Uses Assets/_Shared/toy_lib.py. Bubbles face Blender -Y.
NAME = "SM_Toy_Ancient_PopIt"
COLLECTION = "Toy_PopIt"
SMOOTH = ("Red", "Orange", "Yellow", "Green", "Blue", "Purple")
COLORS = {
    "Red":    (235, 50, 60),
    "Orange": (255, 140, 30),
    "Yellow": (255, 215, 40),
    "Green":  (70, 200, 90),
    "Blue":   (50, 130, 235),
    "Purple": (160, 80, 225),
    "Feet":   (245, 245, 245),
}
ROWS = ["Red", "Orange", "Yellow", "Green", "Blue", "Purple"]
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

R, CZ, T = 1.6, 1.85, 0.3
# disc built from horizontal colour bands (each band a slice of the circle, extruded along Y)
NB = len(ROWS)
for i, part in enumerate(ROWS):
    z1 = R - 2 * R * i / NB                       # band top (relative to the centre)
    z0 = R - 2 * R * (i + 1) / NB                 # band bottom
    pts = []
    for k in range(9):                            # right edge, top -> bottom
        z = z1 + (z0 - z1) * k / 8
        pts.append((_m.sqrt(max(0.0, R * R - z * z)), z))
    for k in range(9):                            # left edge, bottom -> top
        z = z0 + (z1 - z0) * k / 8
        pts.append((-_m.sqrt(max(0.0, R * R - z * z)), z))
    # prism: polygon in the XZ plane via rot (0,0,90) (y -> -x), thickness along Y
    prism(part, [(-x, z + CZ) for x, z in pts], -T / 2, T / 2, rot=(0, 0, 90))
    # bubbles on this band
    zc = (z0 + z1) / 2
    half = _m.sqrt(max(0.0, R * R - zc * zc)) - 0.25
    n = max(1, int(2 * half / 0.48) + 1)
    for k in range(n):
        x = -half + (2 * half) * k / max(1, n - 1) if n > 1 else 0.0
        blob(part, (x, -T / 2, CZ + zc), (0.2, 0.14, 0.2), subdiv=2)
for sx in (1, -1):
    box("Feet", (0.7 * sx, 0, 0.12), (0.5, 0.9, 0.24), bev=0.08)          # little feet holding it upright
finalize()
