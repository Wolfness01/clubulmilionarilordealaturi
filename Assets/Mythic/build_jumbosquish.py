# SM_Toy_Mythic_JumboSquish: big round squishy cat plush (toy #49 "Jumbo Squish Plush", Mythic). Original design.
# Uses Assets/_Shared/toy_lib.py. Faces Blender -Y.
NAME = "SM_Toy_Mythic_JumboSquish"
COLLECTION = "Toy_JumboSquish"
SMOOTH = ("Body", "Belly", "Cheeks")
COLORS = {
    "Body":   (255, 160, 70),    # soft orange
    "Belly":  (255, 235, 210),   # cream belly + muzzle
    "Stripes": (230, 120, 40),   # tabby stripes
    "Eyes":   (25, 22, 28),
    "Cheeks": (255, 140, 160),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

blob("Body", (0, 0, 1.4), (1.5, 1.35, 1.4), subdiv=4)                         # big round body
blob("Belly", (0, -0.7, 1.15), (1.0, 0.7, 0.95))                              # belly patch
blob("Belly", (0, -1.22, 1.75), (0.38, 0.14, 0.24), subdiv=2)                 # muzzle
for sx in (1, -1):
    blob("Body", (0.75 * sx, 0.0, 2.65), (0.38, 0.25, 0.45), (0, 25 * sx, 0), subdiv=2)   # ears
    blob("Cheeks", (0.75 * sx, -0.08, 2.62), (0.22, 0.1, 0.27), (0, 25 * sx, 0), subdiv=1)
    blob("Eyes", (0.42 * sx, -1.22, 2.05), (0.11, 0.06, 0.15), subdiv=2)
    blob("Belly", (0.45 * sx, -1.27, 2.1), (0.035, 0.02, 0.035), subdiv=1)    # eye shine
    blob("Cheeks", (0.75 * sx, -1.05, 1.7), (0.18, 0.06, 0.1), subdiv=1)
    blob("Body", (0.6 * sx, -1.1, 0.25), (0.35, 0.3, 0.22), subdiv=2)        # little feet
    blob("Body", (1.2 * sx, -0.75, 1.3), (0.28, 0.25, 0.32), subdiv=2)       # stubby arms
blob("Cheeks", (0, -1.36, 1.83), (0.07, 0.04, 0.05), subdiv=1)                # nose
for k, z in enumerate((2.55, 2.3, 2.05)):
    box("Stripes", (0, 0.3 + 0.1 * k, z + 0.25), (0.6 - 0.1 * k, 0.4, 0.08), (25, 0, 0), bev=0.03)   # tabby stripes on the head
blob("Body", (0.3, 1.35, 0.8), (0.3, 0.6, 0.25), (35, 0, 25), subdiv=2)       # tail curled round
finalize()
