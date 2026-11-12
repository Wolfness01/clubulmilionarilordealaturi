# SM_Toy_Divine_Hoverboard: futuristic hoverboard floating on glowing thruster beams (toy #80, Divine).
# Original purple/cyan look. Uses Assets/_Shared/toy_lib.py. Nose points Blender -Y.
NAME = "SM_Toy_Divine_Hoverboard"
COLLECTION = "Toy_Hoverboard"
SMOOTH = ("Beams",)
COLORS = {
    "Board":  (130, 50, 210),    # purple deck
    "Grip":   (35, 35, 42),      # grip pad
    "Neon":   (60, 230, 255),    # cyan edge lights (Neon in Studio)
    "Pads":   (60, 62, 70),      # thruster pads
    "Beams":  (90, 210, 255),    # glowing hover beams (Neon + transparency in Studio)
    "Accent": (255, 80, 180),    # pink stripes
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

Z = 1.25                                                                    # hover height
box("Board", (0, 0, Z), (1.15, 2.9, 0.16), bev=0.07)                        # deck
for y, a in ((-1.55, 18), (1.55, -18)):
    box("Board", (0, y, Z + 0.07), (1.05, 0.4, 0.14), (a, 0, 0), bev=0.06)  # kicked-up nose + tail
box("Grip", (0, 0, Z + 0.09), (0.95, 2.5, 0.03), bev=0)
for sx in (1, -1):
    box("Neon", (0.585 * sx, 0, Z), (0.03, 2.8, 0.06), bev=0)               # edge lights
    box("Accent", (0.3 * sx, 0, Z + 0.105), (0.08, 2.3, 0.01), bev=0)       # pink stripes
for y in (-0.85, 0.85):
    cyl("Pads", (0, y, Z - 0.16), 0.4, 0.16, segs=16)                       # thruster pads
    cyl("Neon", (0, y, Z - 0.25), 0.3, 0.04, segs=16)
    cyl("Beams", (0, y, (Z - 0.27) / 2), 0.42, Z - 0.27, segs=16, r2=0.26)   # hover beam down to the pad (wider at the ground)
    cyl("Beams", (0, y, 0.02), 0.5, 0.04, segs=16)                          # glow disc on the ground
finalize()
