from collections import deque
from heapq import heappush, heappop
from itertools import count

with open("input.txt") as f:
    grids = f.read().split("\n\n")
    
def find_inst(robot, paths, shelters):
    q = deque([robot])
    seen = {robot}
    distance = 0

    while q:
        for _ in range(len(q)):
            cy, cx = q.popleft()

            if (cy, cx) in shelters:
                return distance

            for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nxt = (cy + dy, cx + dx)

                if nxt in paths and nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)

        distance += 1

    return -1

def find_mult_inst(robots, paths, shelters):
    distances = {}
    q = deque()

    for shelter in shelters:
        distances[shelter] = 0
        q.append(shelter)

    while q:
        cy, cx = q.popleft()

        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nxt = (cy + dy, cx + dx)

            if nxt in paths and nxt not in distances:
                distances[nxt] = distances[(cy, cx)] + 1
                q.append(nxt)

    def heuristic(state):
        return max(distances[pos] for pos in state)

    start = tuple(robots)

    if any(pos not in distances for pos in start):
        return -1

    pq = []
    tie = count()

    heappush(pq, (heuristic(start), next(tie), 0, start))
    best = {start: 0}

    while pq:
        f, _, g, state = heappop(pq)

        if g != best[state]:
            continue

        if all(pos in shelters for pos in state):
            return g

        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nxt = tuple(
                (y + dy, x + dx) if (y + dy, x + dx) in paths else (y, x)
                for y, x in state
            )

            new_g = g + 1

            if new_g < best.get(nxt, float("inf")):
                best[nxt] = new_g
                heappush(
                    pq,
                    (new_g + heuristic(nxt), next(tie), new_g, nxt)
                )

    return -1
    
def solve_individual(grid):
    grid = grid.split("\n")
    robots = []
    paths = set()
    shelters = set()
    height = len(grid)
    width = len(grid[0])
    for y in range(height):
        for x in range(width):
            if grid[y][x] == "@":
                robots.append((y, x))
            elif grid[y][x] == ".":
                paths.add((y, x))
            elif grid[y][x] == "S":
                shelters.add((y, x))
    paths |= set(robots)
    paths |= shelters
    result1 = 0
    for robot in robots:
        result1 += find_inst(robot, paths, shelters)

    return result1, find_mult_inst(robots, paths, shelters)
    
    
result1 = 1    
result2 = 1    
for grid in grids:
    part1, part2 = solve_individual(grid)
    result1 *= part1
    result2 *= part2
    
print(result1, result2)
