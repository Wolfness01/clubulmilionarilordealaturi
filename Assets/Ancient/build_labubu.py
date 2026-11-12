# SM_Toy_Ancient_Labubu: fluffy little monster plush with tall ears, big round eyes and a toothy grin
# (toy #95 "Labubu", Ancient). User's choice of the Labubu-style look (2026-11-09); close to Pop Mart's
# character, so if moderation flags it, change the ears/teeth here. Uses Assets/_Shared/toy_lib.py. Faces -Y.
NAME = "SM_Toy_Ancient_Labubu"
COLLECTION = "Toy_Labubu"
SMOOTH = ("Fur", "Face", "Inner")
COLORS = {
    "Fur":   (245, 175, 195),    # pink fluffy fur
    "Face":  (255, 230, 215),    # pale face patch
    "Inner": (230, 120, 160),    # inner ears + feet pads
    "Eyes":  (30, 25, 35),
    "Shine": (255, 255, 255),
    "Teeth": (250, 250, 245),
    "Mouth": (150, 40, 60),
}
exec(open(r"C:\Users\adria\Desktop\RBX\Steal a present!\Assets\_Shared\toy_lib.py", encoding="utf-8").read())
new_parts()
import math as _m

blob("Fur", (0, 0.1, 0.85), (0.85, 0.75, 0.85))                            # body
for sx in (1, -1):
    blob("Fur", (0.42 * sx, -0.35, 0.22), (0.3, 0.4, 0.22), subdiv=2)       # feet
    blob("Inner", (0.42 * sx, -0.72, 0.24), (0.18, 0.04, 0.12), subdiv=1)
    blob("Fur", (0.82 * sx, -0.1, 1.0), (0.22, 0.25, 0.42), (0, 20 * sx, 0), subdiv=2)   # arms
blob("Fur", (0, -0.05, 2.15), (0.95, 0.85, 0.85))                          # big head
blob("Face", (0, -0.62, 2.05), (0.72, 0.32, 0.6))                          # pale face
for sx in (1, -1):
    blob("Fur", (0.42 * sx, 0.0, 3.15), (0.22, 0.14, 0.62), (0, 12 * sx, 0), subdiv=2)   # tall ears
    blob("Inner", (0.43 * sx, -0.11, 3.15), (0.12, 0.05, 0.45), (0, 12 * sx, 0), subdiv=1)
    blob("Eyes", (0.3 * sx, -0.9, 2.28), (0.17, 0.06, 0.2), subdiv=2)        # big round eyes
    blob("Shine", (0.35 * sx, -0.95, 2.36), (0.05, 0.02, 0.05), subdiv=1)
# wide grin with a row of pointy teeth
box("Mouth", (0, -0.9, 1.88), (0.75, 0.04, 0.18), bev=0.03)
for k in range(9):
    x = -0.32 + 0.08 * k
    cyl("Teeth", (x, -0.93, 1.92), 0.04, 0.12, r2=0.0, rot=(180, 0, 0), segs=4)   # pointy teeth (point down)
finalize()
