# SM_Toy_Divine_Telescope: brass and navy telescope on a wooden tripod, pointing up at the sky (toy #79, Divine).
# Uses Assets/_Shared/toy_lib.py. Points up and toward Blender -Y.
NAME = "SM_Toy_Divine_Telescope"
COLLECTION = "Toy_Telescope"
COLORS = {
    "Tube":   (35, 55, 120),     # navy tube
    "Brass":  (225, 175, 60),    # brass rings, eyepiece, finder
    "Wood":   (150, 95, 50),     # tripod legs
    "Lens":   (110, 190, 240),   # objective lens
    "Stars":  (255, 230, 120),   # little stars on the tube
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

HEAD = (0, 0.1, 2.0)
for k in range(3):
    a = _m.radians(90 + 120 * k)
    fx, fy = 1.05 * _m.cos(a), 0.1 + 1.05 * _m.sin(a)
    L = _m.dist((fx, fy, 0), HEAD)
    mid = ((fx + HEAD[0]) / 2, (fy + HEAD[1]) / 2, HEAD[2] / 2)
    tilt = _m.degrees(_m.asin(_m.hypot(fx - HEAD[0], fy - HEAD[1]) / L))
    yaw = _m.degrees(_m.atan2(fy - HEAD[1], fx - HEAD[0]))
    box("Wood", mid, (0.12, 0.12, L), (0, -tilt, yaw), bev=0.02)           # tripod legs
cyl("Brass", HEAD, 0.2, 0.2, segs=12)                                      # mount
# tube pointing up-forward
TILT = 40                                                                  # degrees up from horizontal
r = _m.radians(TILT)
def T(d):
    """Point d along the tube axis from the mount (toward -Y and up)."""
    return (0.0, HEAD[1] - d * _m.cos(r), HEAD[2] + 0.25 + d * _m.sin(r))
RX = 90 - TILT                                                             # cylinder axis Z -> along the tube
cyl("Tube", T(0.1), 0.24, 2.4, rot=(RX, 0, 0), segs=16)
cyl("Tube", T(1.25), 0.3, 0.3, rot=(RX, 0, 0), segs=16)                   # dew shield
cyl("Lens", T(1.41), 0.25, 0.03, rot=(RX, 0, 0), segs=16)
for d in (-0.6, 0.3, 1.05):
    torus("Brass", T(d), 0.25, 0.035, rot=(RX, 0, 0), seg=16, ring=3)      # brass rings
cyl("Brass", T(-1.2), 0.1, 0.3, rot=(RX, 0, 0), segs=10)                  # eyepiece
cyl("Brass", (0, T(0.4)[1], T(0.4)[2] + 0.33), 0.06, 0.6, rot=(RX, 0, 0), segs=8)   # finder scope
for d in (-0.3, 0.6):
    p = T(d)
    box("Stars", (0.25, p[1], p[2]), (0.03, 0.12, 0.12), (RX, 45, 0), bev=0)   # little star decals
finalize()
