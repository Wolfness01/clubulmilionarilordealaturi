# SM_Toy_Mythic_CapybaraPlush: chill capybara plush with an orange on its head (toy #56, Mythic).
# Uses Assets/_Shared/toy_lib.py. Faces Blender -Y.
NAME = "SM_Toy_Mythic_CapybaraPlush"
COLLECTION = "Toy_CapybaraPlush"
SMOOTH = ("Fur", "Snout", "Orange")
COLORS = {
    "Fur":    (165, 115, 70),    # capybara brown
    "Snout":  (120, 80, 50),     # darker snout + ears
    "Eyes":   (22, 20, 24),
    "Orange": (255, 140, 30),    # the orange on its head
    "Leaf":   (70, 170, 60),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

box("Fur", (0, 0.35, 0.95), (1.7, 2.3, 1.55), bev=0.6)                   # chunky barrel body
box("Fur", (0, -0.85, 1.55), (1.4, 1.1, 1.15), bev=0.45)                 # big boxy head
box("Snout", (0, -1.45, 1.35), (1.05, 0.25, 0.6), bev=0.12)              # flat snout front
for sx in (1, -1):
    blob("Snout", (0.12 * sx, -1.58, 1.5), (0.05, 0.03, 0.08), subdiv=1)  # nostrils
    blob("Eyes", (0.45 * sx, -1.32, 1.82), (0.07, 0.05, 0.05), subdiv=2)  # sleepy half-closed eyes
    blob("Snout", (0.5 * sx, -0.45, 2.15), (0.16, 0.1, 0.12), subdiv=2)   # little ears
    for y in (-0.4, 0.95):
        box("Snout", (0.5 * sx, y, 0.12), (0.4, 0.45, 0.24), bev=0.08)    # stubby feet
box("Snout", (0, -1.58, 1.18), (0.4, 0.03, 0.04), bev=0)                  # mouth line
# the orange balanced on its head
blob("Orange", (0, -0.75, 2.38), (0.38, 0.38, 0.33), subdiv=3)
blob("Leaf", (0.12, -0.72, 2.72), (0.14, 0.07, 0.04), (0, 0, 30), subdiv=1)
cyl("Snout", (0, -0.75, 2.72), 0.03, 0.08, segs=6)
finalize()
