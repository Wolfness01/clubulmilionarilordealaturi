# SM_Toy_Epic_RCHelicopter: toy RC helicopter on its skids (toy #32, Epic). Uses Assets/_Shared/toy_lib.py.
# Nose points Blender -Y.
NAME = "SM_Toy_Epic_RCHelicopter"
COLLECTION = "Toy_RCHelicopter"
SCALE = 0.92     # keeps nose-to-tail inside the 3.7-stud pad
SMOOTH = ("Body", "Glass")
COLORS = {
    "Body":   (240, 80, 30),     # orange-red body
    "Stripe": (245, 245, 245),   # white stripe + tail fin tip
    "Glass":  (110, 190, 240),   # bubble cockpit
    "Dark":   (35, 35, 40),      # rotors, skids, mast
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

blob("Body", (0, 0.15, 1.15), (0.75, 1.0, 0.65))                         # main body
blob("Glass", (0, -0.55, 1.2), (0.62, 0.6, 0.52))                          # bubble cockpit
box("Stripe", (0, 0.2, 1.15), (1.52, 0.35, 0.18), bev=0.05)                # white belly band
cyl("Body", (0, 1.4, 1.3), 0.2, 1.6, axis='Y', r2=0.1, segs=10)            # tail boom
box("Body", (0, 2.15, 1.55), (0.08, 0.35, 0.6), (-15, 0, 0), bev=0.02)     # tail fin
box("Stripe", (0, 2.2, 1.8), (0.09, 0.2, 0.15), (-15, 0, 0), bev=0)
cyl("Dark", (0.08, 2.15, 1.45), 0.04, 0.1, axis='X', segs=8)               # tail rotor hub
box("Dark", (0.12, 2.15, 1.45), (0.03, 0.08, 0.6), (40, 0, 0), bev=0)      # tail rotor blade
cyl("Dark", (0, 0.05, 1.9), 0.06, 0.4, segs=8)                             # rotor mast
cyl("Dark", (0, 0.05, 2.1), 0.14, 0.1, segs=10)                            # rotor hub
for a in (20, 110):
    box("Dark", (0, 0.05, 2.15), (3.2, 0.2, 0.04), (0, 0, a), bev=0.01)    # main rotor (2 blades crossing)
for sx in (1, -1):
    box("Dark", (0.6 * sx, 0.05, 0.08), (0.08, 1.9, 0.08), bev=0)          # skids
    for y in (-0.45, 0.55):
        box("Dark", (0.48 * sx, y, 0.35), (0.06, 0.06, 0.55), (0, -20 * sx, 0), bev=0)   # skid struts
finalize()
