# SM_Toy_Mythic_LavaLamp: retro lava lamp with glowing blobs floating in coloured liquid (toy #54, Mythic).
# Uses Assets/_Shared/toy_lib.py.
NAME = "SM_Toy_Mythic_LavaLamp"
COLLECTION = "Toy_LavaLamp"
SMOOTH = ("Liquid", "Lava")
COLORS = {
    "Metal":  (195, 200, 210),   # silver base + cap
    "Liquid": (120, 60, 200),    # purple liquid (Glass in Studio)
    "Lava":   (255, 110, 40),    # glowing orange blobs (Neon in Studio)
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

cyl("Metal", (0, 0, 0.55), 0.85, 1.1, segs=20, r2=0.45)                 # cone base
cyl("Metal", (0, 0, 0.06), 0.88, 0.12, segs=20)
cyl("Liquid", (0, 0, 2.15), 0.48, 2.1, segs=20, r2=0.3)                  # glass bottle (tapers up)
blob("Liquid", (0, 0, 1.25), (0.5, 0.5, 0.2), subdiv=2)                  # rounded shoulder at the bottom
cyl("Metal", (0, 0, 3.35), 0.3, 0.3, segs=16, r2=0.2)                    # cap
for (x, y, z, rx, rz) in ((0.0, 0.0, 1.35, 0.35, 0.18), (0.1, -0.05, 1.85, 0.22, 0.3), (-0.12, 0.05, 2.4, 0.2, 0.22),
                          (0.06, -0.02, 2.85, 0.15, 0.18), (-0.05, 0.08, 2.05, 0.12, 0.12)):
    blob("Lava", (x, y, z), (rx, rx, rz), subdiv=2)                      # lava blobs (poke slightly out of the glass)
finalize()
