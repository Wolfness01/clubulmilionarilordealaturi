# SM_Toy_Godly_Jetpack: toy jetpack with twin rocket tanks, fins and glowing flames (toy #60, Godly).
# Uses Assets/_Shared/toy_lib.py. Back-plate faces Blender -Y (straps toward the player).
NAME = "SM_Toy_Godly_Jetpack"
COLLECTION = "Toy_Jetpack"
SMOOTH = ("Flames",)
COLORS = {
    "Tanks":  (200, 205, 215),   # silver tanks
    "Red":    (215, 40, 45),     # nose cones, fins
    "Pack":   (40, 40, 48),      # back plate, straps
    "Panel":  (255, 205, 40),    # yellow control panel
    "Glow":   (60, 230, 255),    # panel lights
    "Flames": (255, 140, 30),    # rocket flames (Neon in Studio)
    "Core":   (255, 235, 120),   # flame cores
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

for sx in (1, -1):
    x = 0.55 * sx
    cyl("Flames", (x, 0.15, 0.45), 0.08, 0.9, r2=0.32, segs=12)          # flame cone (narrow at the bottom)
    cyl("Core", (x, 0.15, 0.55), 0.04, 0.6, r2=0.18, segs=10)
    cyl("Pack", (x, 0.15, 1.0), 0.28, 0.22, r2=0.36, segs=14)            # nozzle
    cyl("Tanks", (x, 0.15, 1.85), 0.42, 1.5, segs=16)                    # tank
    cyl("Red", (x, 0.15, 2.9), 0.42, 0.6, r2=0.05, segs=16)              # nose cone
    torus("Red", (x, 0.15, 2.35), 0.43, 0.04, seg=16, ring=3)            # band
    for a in (0, 90 * sx):
        box("Red", (x + 0.38 * sx if a else x, 0.15 + (0 if a else 0.38), 1.25), (0.06 if a else 0.6, 0.6 if a else 0.06, 0.55), bev=0.02)   # fins
box("Pack", (0, -0.25, 1.85), (1.0, 0.25, 1.4), bev=0.08)                # back plate between the tanks
box("Panel", (0, -0.39, 2.1), (0.6, 0.04, 0.4), bev=0.02)                # control panel
for x in (-0.15, 0.0, 0.15):
    box("Glow", (x, -0.42, 2.15), (0.08, 0.02, 0.08), bev=0)
for sx in (1, -1):
    box("Pack", (0.3 * sx, -0.42, 1.75), (0.14, 0.05, 1.6), bev=0.02)   # shoulder straps
finalize()
