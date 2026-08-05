import math
import os

if os.name == 'nt':
    os.system('')

FILL = True

L = 60
H = 60
w, h = os.get_terminal_size()
h = h - 1
t_min, t_max, steps = 0, math.pi, 10000

f_x = lambda t: int(L * (math.sin(t))**3)
f_y = lambda t: (H * (math.cos(t) - ((5/13)*math.cos(2*t)) 
                      - ((2/13)*math.cos(3*t)) 
                      - ((1/13)*math.cos(4*t))) + ((17/13)* H))

pts = [(f_x(t), f_y(t), t) for t in [t_min + i * (t_max - t_min) / steps for i in range(steps + 1)]]

xs = [p[0] for p in pts]
ys = [p[1] for p in pts]
min_x, max_x = min(xs), max(xs)
min_y, max_y = min(ys), max(ys)

def to_grid(x, y):
    return int(x), int((y - min_y) / (max_y - min_y) * (h - 1))

grid = [[" " for _ in range(w)] for _ in range(h)]

for x, y, t in pts:
    gx, gy = to_grid(x, y)
    grid[h - 1 - gy][int(w / 2) + gx] = "*"
    grid[h - 1 - gy][int(w / 2) - gx] = "*"

for row in grid:
    print("\x1b[1;31m" + "".join(row) + "\x1b[0m")
