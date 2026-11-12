# SM_Toy_Uncommon_JumpingFrog: crouched toy jumping frog, ready to spring (toy #10, Uncommon).
# Uses Assets/_Shared/toy_lib.py. Green like a classic frog: give it an EmeraldColor override in Studio.
NAME = "SM_Toy_Uncommon_JumpingFrog"
COLLECTION = "Toy_JumpingFrog"
SCALE = 1.15
SMOOTH = ("Skin", "Belly")
COLORS = {
    "Skin":   (70, 185, 55),    # frog green
    "Belly":  (205, 232, 115),  # pale yellow-green
    "Eyes":   (250, 250, 250),  # eye whites
    "Pupils": (15, 15, 18),
    "Mouth":  (150, 30, 40),    # dark red smile
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()

blob("Skin", (0, 0.15, 0.78), (1.0, 1.25, 0.7), (18, 0, 0))            # body, front raised
blob("Skin", (0, -0.75, 1.18), (0.85, 0.65, 0.5))                       # head
blob("Belly", (0, -0.78, 0.82), (0.7, 0.35, 0.35))                      # throat/belly
box("Mouth", (0, -1.385, 1.08), (0.6, 0.05, 0.06), bev=0)               # smile
for sx in (1, -1):
    blob("Skin", (0.42 * sx, -0.78, 1.55), (0.3, 0.3, 0.3), subdiv=2)       # eye bumps
    blob("Eyes", (0.45 * sx, -0.98, 1.6), (0.22, 0.14, 0.22), subdiv=2)     # eye whites
    blob("Pupils", (0.47 * sx, -1.11, 1.62), (0.1, 0.05, 0.12), subdiv=2)   # pupils
    blob("Skin", (0.9 * sx, 0.55, 0.48), (0.36, 0.85, 0.42), (0, 0, 20 * sx), subdiv=2)   # back thighs
    blob("Skin", (1.08 * sx, 0.0, 0.06), (0.45, 0.62, 0.08), subdiv=2)                  # back feet
    box("Skin", (0.55 * sx, -0.75, 0.3), (0.15, 0.15, 0.5), (10, 0, 0), bev=0.05)       # front legs
    blob("Skin", (0.6 * sx, -0.95, 0.04), (0.3, 0.3, 0.06), subdiv=2)                   # front feet
    blob("Belly", (0.35 * sx, 0.35, 1.38), (0.18, 0.18, 0.08), subdiv=2)                # back spots
finalize()
