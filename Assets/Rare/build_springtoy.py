# SM_Toy_Rare_SpringToy: rainbow coil spring arching like it's walking down a step (toy #18, Rare).
# Generic, no brand. Uses Assets/_Shared/toy_lib.py. Coils are rings placed along a half-circle arch.
NAME = "SM_Toy_Rare_SpringToy"
COLLECTION = "Toy_SpringToy"
COLORS = {
    "Red":    (230, 40, 45),
    "Orange": (255, 130, 25),
    "Yellow": (255, 215, 35),
    "Green":  (60, 190, 70),
    "Blue":   (40, 110, 230),
    "Purple": (150, 60, 210),
}
BANDS = ["Red", "Orange", "Yellow", "Green", "Blue", "Purple"]
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

ARCH_R = 1.15           # radius of the arch the coils follow
COIL_R = 0.6            # radius of each coil
WIRE = 0.075
N = 26                  # coils in the arch
# arch in the XZ plane, ends resting on the pad, coil axis along the arch tangent
for k in range(N):
    t = k / (N - 1)
    a = _m.pi * t                                   # 0 .. pi
    x = ARCH_R * _m.cos(a)
    z = WIRE + ARCH_R * _m.sin(a)                    # end coils lie flat on the pad
    # ring lies flat (axis Z); turn its axis to follow the arch tangent (-sin a, 0, cos a)
    tilt = -_m.degrees(a)                            # rotate about Y
    torus(BANDS[min(int(t * len(BANDS)), len(BANDS) - 1)], (x, 0, z), COIL_R, WIRE, rot=(0, tilt, 0), seg=10, ring=4)
# a couple of extra flat coils stacked at each end (the part still resting)
for xs, band in ((ARCH_R, BANDS[0]), (-ARCH_R, BANDS[-1])):
    for k in range(1, 3):
        torus(band, (xs, 0, WIRE + 0.15 * k), COIL_R, WIRE, seg=10, ring=4)
finalize()
