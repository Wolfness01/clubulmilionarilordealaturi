# SM_Toy_Mythic_Console: tall two-tone next-gen style console standing on its round base (toy #53, Mythic).
# User asked for a PS4/PS5-like look (2026-11-09). No logos, no PlayStation symbols; still close to Sony's
# design, so if moderation flags it, change the panel shape/colours here.
# Uses Assets/_Shared/toy_lib.py. Front edge faces Blender -Y.
NAME = "SM_Toy_Mythic_Console"
COLLECTION = "Toy_Console"
COLORS = {
    "Core":   (25, 25, 30),      # black middle
    "Panels": (245, 246, 250),   # white side panels
    "Glow":   (40, 120, 255),    # blue light strips (Neon in Studio)
    "Base":   (35, 35, 40),      # round stand
    "Ports":  (120, 125, 135),   # buttons, ports, vents
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

cyl("Base", (0, 0, 0.08), 0.85, 0.16, segs=20)                            # round stand
cyl("Base", (0, 0, 0.2), 0.3, 0.12, segs=12)
box("Core", (0, 0, 1.8), (0.6, 1.8, 3.1), bev=0.06)                       # black core
# white side panels flaring wider and taller than the core (outline in YZ, extruded along X)
panel = [(-0.95, 0.28), (0.95, 0.28), (1.12, 1.6), (1.18, 2.9), (0.95, 3.5), (0.3, 3.68),
         (-0.45, 3.62), (-1.05, 3.3), (-1.18, 2.0), (-1.08, 0.9)]
for sx in (1, -1):
    x0, x1 = (0.31, 0.39) if sx > 0 else (-0.39, -0.31)
    prism("Panels", panel, x0, x1)
    box("Glow", (0.31 * sx, -0.92, 1.85), (0.04, 0.03, 3.0), bev=0)       # blue strip along the front gap
    box("Glow", (0.31 * sx, 0.0, 3.36), (0.04, 1.8, 0.03), bev=0)         # and along the top gap
# front details on the core
box("Ports", (0.12, -0.91, 0.55), (0.14, 0.03, 0.06), bev=0)              # USB ports
box("Ports", (-0.12, -0.91, 0.55), (0.14, 0.03, 0.06), bev=0)
box("Ports", (0, -0.91, 1.0), (0.3, 0.03, 0.04), bev=0)                   # power / eject buttons
box("Ports", (0, -0.91, 1.15), (0.3, 0.03, 0.04), bev=0)
box("Ports", (0.22, -0.4, 3.36), (0.04, 0.9, 0.02), bev=0)                # top vent slots
box("Ports", (-0.22, -0.4, 3.36), (0.04, 0.9, 0.02), bev=0)
finalize()
