# SM_Toy_Epic_WalkieTalkies: pair of toy walkie-talkies, one leaning on the other (toy #28, Epic).
# Uses Assets/_Shared/toy_lib.py. Fronts face Blender -Y.
NAME = "SM_Toy_Epic_WalkieTalkies"
COLLECTION = "Toy_WalkieTalkies"
COLORS = {
    "Body":    (255, 195, 30),   # yellow cases
    "Dark":    (40, 40, 48),     # antennas, grille, side grips
    "Screen":  (140, 225, 200),  # little LCD
    "Buttons": (220, 45, 45),    # red talk buttons
    "Keys":    (40, 110, 220),   # blue channel buttons
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

def radio(cx, tilt):
    """One walkie-talkie standing on its base at x = cx, tilted about Y by tilt degrees."""
    def P(x, z):
        # rotate a point (x, z) of the upright radio about its bottom-centre
        r = _m.radians(tilt)
        return (cx + x * _m.cos(r) + z * _m.sin(r), -x * _m.sin(r) + z * _m.cos(r))
    def B(part, x, y, z, s, bev=0.04):
        px, pz = P(x, z)
        box(part, (px, y, pz), s, (0, tilt, 0), bev=bev)
    B("Body", 0, 0, 0.95, (0.85, 0.48, 1.9), bev=0.15)                  # case
    B("Dark", 0, -0.245, 1.35, (0.6, 0.02, 0.5), bev=0)                 # speaker grille
    for k in range(4):
        B("Body", 0, -0.255, 1.18 + 0.11 * k, (0.5, 0.02, 0.04), bev=0)  # grille slots
    B("Screen", 0, -0.245, 0.75, (0.55, 0.02, 0.3), bev=0)               # LCD
    B("Buttons", 0, -0.25, 0.4, (0.3, 0.04, 0.18), bev=0.02)             # talk button
    for x in (-0.22, 0.22):
        B("Keys", x, -0.25, 0.4, (0.12, 0.04, 0.12), bev=0.02)
    for sx in (1, -1):
        B("Dark", 0.43 * sx, 0, 0.95, (0.04, 0.4, 1.3), bev=0)           # side grips
    px, pz = P(0.25, 2.25)
    cyl("Dark", (px, 0.05, pz), 0.07, 0.75, rot=(0, tilt, 0), segs=8)    # antenna
    px, pz = P(0.25, 2.65)
    blob("Dark", (px, 0.05, pz), (0.1, 0.1, 0.1), subdiv=1)
radio(-0.55, 0)
radio(0.72, -12)          # leans onto the first one
finalize()
