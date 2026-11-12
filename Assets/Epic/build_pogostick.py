# SM_Toy_Epic_PogoStick: pogo stick standing in a display base (toy #34, Epic). Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Epic_PogoStick"
COLLECTION = "Toy_PogoStick"
COLORS = {
    "Frame":  (220, 40, 45),     # red frame
    "Grips":  (35, 35, 40),      # handle grips + rubber foot
    "Spring": (200, 205, 215),   # silver spring + shaft
    "Pegs":   (255, 205, 40),    # yellow foot pegs
    "Base":   (70, 72, 80),      # display base
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

cyl("Base", (0, 0, 0.1), 0.85, 0.2, segs=18)                             # display base
cyl("Base", (0, 0, 0.3), 0.3, 0.25, segs=12)                             # socket
cyl("Grips", (0, 0, 0.5), 0.17, 0.3, segs=12)                            # rubber foot
cyl("Spring", (0, 0, 1.15), 0.09, 1.1, segs=10)                          # lower shaft
for k in range(9):
    torus("Spring", (0, 0, 0.85 + 0.075 * k), 0.2, 0.035, seg=12, ring=4)  # spring coils
cyl("Frame", (0, 0, 1.25), 0.25, 0.12, segs=14)                          # spring collar
box("Frame", (0, 0, 1.38), (0.95, 0.22, 0.12), bev=0.04)                 # peg bar
for sx in (1, -1):
    box("Pegs", (0.42 * sx, -0.05, 1.42), (0.34, 0.38, 0.1), bev=0.03)   # foot pegs
cyl("Frame", (0, 0, 2.55), 0.11, 2.3, segs=12)                           # main tube
box("Frame", (0, 0, 3.7), (1.3, 0.14, 0.14), bev=0.04)                   # handlebar
for sx in (1, -1):
    cyl("Grips", (0.55 * sx, 0, 3.7), 0.11, 0.42, axis='X', segs=10)     # grips
box("Pegs", (0, -0.12, 3.4), (0.24, 0.04, 0.24), (0, 45, 0), bev=0)      # star badge
finalize()
