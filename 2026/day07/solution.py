from collections import defaultdict
from z3 import Solver, FreshReal

with open('input.txt') as f:
    lines = f.read().split("\n")
    
solver = Solver()
coordinates = defaultdict(lambda: (FreshReal(), FreshReal()))
    
def word_to_coord(w):
    return tuple(map(int, w.split(',')))

for line in lines:
    words = line.split()
    if words[2] == "at":
        y, x = word_to_coord(words[-1])
    elif words[-2] == "from":
        dy, dx = word_to_coord(words[2])
        oy, ox = coordinates[words[-1]]
        y, x = oy+dy, ox+dx
    else:
        y1, x1 = coordinates[words[-1]]
        y2, x2 = coordinates[words[-3]]
        y, x = (y1+y2)/2, (x1+x2)/2
    py, px = coordinates[words[0]]
    solver.add(py==y, px==x)

solver.check()
model = solver.model()

for name in ("SHOVEL", "X"):
    print(",".join(map(str,[model[coord] for coord in coordinates[name]])))
