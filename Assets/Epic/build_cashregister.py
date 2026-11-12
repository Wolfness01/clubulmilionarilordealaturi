# SM_Toy_Epic_CashRegister: toy cash register with keypad, display, open drawer with coins and bills
# (toy #30, Epic). Uses Assets/_Shared/toy_lib.py. Keypad faces Blender -Y.
NAME = "SM_Toy_Epic_CashRegister"
COLLECTION = "Toy_CashRegister"
COLORS = {
    "Body":    (215, 45, 60),    # red body
    "Keys":    (245, 245, 240),  # white keys
    "Keys2":   (255, 205, 40),   # yellow function keys
    "Display": (35, 40, 45),     # display housing
    "Digits":  (120, 235, 120),  # glowing green digits
    "Drawer":  (195, 200, 210),  # silver drawer
    "Coins":   (240, 190, 60),
    "Bills":   (110, 190, 100),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

SLOPE = 18                                                               # keypad slopes down toward the front
box("Body", (0, 0.15, 0.5), (2.5, 1.9, 1.0), bev=0.1)                    # base (drawer level)
box("Body", (0, 0.35, 1.25), (2.3, 1.4, 0.6), (SLOPE, 0, 0), bev=0.1)    # sloped keypad block
box("Display", (0, 0.8, 1.6), (0.3, 0.2, 0.4), bev=0.03)                 # display post
box("Display", (0, 0.75, 2.0), (1.1, 0.25, 0.6), (10, 0, 0), bev=0.06)   # display
box("Digits", (0, 0.61, 2.03), (0.9, 0.03, 0.3), (10, 0, 0), bev=0)
# keypad grid on the slope: rotate key positions with the block
s = _m.radians(SLOPE)
for r in range(3):
    for c in range(4):
        part = "Keys2" if c == 3 else "Keys"
        ly, lz = -0.42 + 0.32 * r, 0.33                                  # local offset on the block top
        yy = 0.35 + ly * _m.cos(s) - lz * _m.sin(s)
        zz = 1.25 + ly * _m.sin(s) + lz * _m.cos(s)
        box(part, (-0.75 + 0.42 * c, yy, zz), (0.32, 0.24, 0.1), (SLOPE, 0, 0), bev=0.03)
# drawer pulled out with coins and bills
box("Drawer", (0, -0.95, 0.35), (2.0, 0.6, 0.5), bev=0.04)
box("Body", (0, -1.26, 0.38), (0.5, 0.04, 0.12), bev=0)                   # drawer handle
for x in (-0.7, -0.35):
    for k in range(3):
        cyl("Coins", (x, -0.95, 0.62 + 0.07 * k), 0.14, 0.06, segs=12)
for x, a in ((0.25, -6), (0.65, 8)):
    box("Bills", (x, -0.95, 0.63), (0.32, 0.5, 0.06), (0, 0, a), bev=0)
finalize()
