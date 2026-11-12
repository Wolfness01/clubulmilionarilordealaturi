# SM_Toy_Epic_ChatteringTeeth: wind-up chattering teeth on little feet, mouth open (toy #36, Epic).
# Uses Assets/_Shared/toy_lib.py. Faces Blender -Y.
NAME = "SM_Toy_Epic_ChatteringTeeth"
COLLECTION = "Toy_ChatteringTeeth"
SMOOTH = ("Gums", "Tongue")
COLORS = {
    "Gums":   (220, 45, 65),     # red gums
    "Teeth":  (250, 250, 245),
    "Tongue": (245, 120, 150),
    "Feet":   (255, 170, 30),    # orange feet
    "Key":    (195, 200, 210),   # silver wind-up key
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

OPEN = 28                                                  # how far the top jaw is open (degrees)
for sx in (1, -1):
    blob("Feet", (0.55 * sx, -0.15, 0.18), (0.38, 0.6, 0.18), subdiv=2)    # feet
    box("Feet", (0.55 * sx, 0.15, 0.45), (0.18, 0.18, 0.4), bev=0.05)       # legs
# lower jaw
blob("Gums", (0, 0.05, 0.95), (1.25, 0.95, 0.32))
blob("Tongue", (0, 0.15, 1.12), (0.75, 0.55, 0.14), subdiv=2)
# lower teeth around the front arc
for k in range(7):
    a = _m.radians(-150 + 20 * k)
    box("Teeth", (1.0 * _m.cos(a), 0.05 + 0.75 * _m.sin(a), 1.25), (0.26, 0.2, 0.28), (0, 0, _m.degrees(a) + 90), bev=0.05)
# upper jaw hinged at the back, opened up
hinge_y, hinge_z = 0.75, 1.25
def up(y, z):
    r = _m.radians(-OPEN)                    # front of the jaw swings up
    dy, dz = y - hinge_y, z - hinge_z
    return (hinge_y + dy * _m.cos(r) - dz * _m.sin(r), hinge_z + dy * _m.sin(r) + dz * _m.cos(r))
y, z = up(0.05, 1.62)
blob("Gums", (0, y, z), (1.25, 0.95, 0.3), (-OPEN, 0, 0))
for k in range(7):
    a = _m.radians(-150 + 20 * k)
    y, z = up(0.05 + 0.75 * _m.sin(a), 1.36)
    box("Teeth", (1.0 * _m.cos(a), y, z), (0.26, 0.2, 0.28), (-OPEN, 0, _m.degrees(a) + 90), bev=0.05)
# wind-up key out of the back
cyl("Key", (0, 1.05, 1.15), 0.07, 0.5, axis='Y', segs=8)
box("Key", (0, 1.32, 1.15), (0.7, 0.07, 0.35), bev=0.05)
for sx in (1, -1):
    blob("Key", (0.38 * sx, 1.32, 1.15), (0.15, 0.06, 0.2), subdiv=1)
finalize()
