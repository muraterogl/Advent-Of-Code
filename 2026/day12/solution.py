import heapq
from collections import deque

with open("input.txt") as f:
    F = f.read().strip().split("\n\n\n")

EXPANSIONS = 8

U, R, D, L = range(4)
DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

rooms = {}

for block in F:
    sections = block.split("\n\n")
    name = sections.pop(0).split('"')[1]
    rooms[name] = [section.splitlines() for section in sections]

N = len(rooms["T"][0])
mid = N // 2

DOORS = [
    (0, mid),
    (mid, N - 1),
    (N - 1, mid),
    (mid, 0)
]


def dist(G):
    N = len(G)
    result = {}

    for d1, (r, c) in enumerate(DOORS):
        Q = deque([(r, c)])
        V = {(r, c): 0}

        while Q:
            r, c = Q.popleft()
            distance = V[(r, c)] + 1

            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc

                if not (0 <= nr < N and 0 <= nc < N):
                    continue

                if G[nr][nc] == "#" or (nr, nc) in V:
                    continue

                V[(nr, nc)] = distance
                Q.append((nr, nc))

        for d2, (r, c) in enumerate(DOORS):
            if (r, c) in V:
                result.setdefault(d1, {})[d2] = V[(r, c)]

    return result


def expand(G, D):
    N = len(G)
    result = {}

    for d1, (r, c) in enumerate(DOORS):
        Q = [(0, r, c, d1)]
        V = {}

        while Q:
            distance, r, c, d = heapq.heappop(Q)
            key = (r, c, d)

            if key in V:
                continue

            V[key] = distance

            for nd, cost in D[G[r][c]][d].items():
                heapq.heappush(
                    Q, (distance + cost, r, c, nd)
                )

            dr, dc = DIRS[d]
            nr, nc = r + dr, c + dc

            if not (0 <= nr < N and 0 <= nc < N):
                continue

            heapq.heappush(
                Q, (distance + 1, nr, nc, (d + 2) % 4)
            )

        for d2, (r, c) in enumerate(DOORS):
            key = (r, c, d2)

            if key in V:
                result.setdefault(d1, {})[d2] = V[key]

    return result


# Initial distances
D = {
    name: dist(room[1])
    for name, room in rooms.items()
}

# Expansions
for _ in range(EXPANSIONS + 1):
    D = {
        name: expand(room[0], D)
        for name, room in rooms.items()
    }

print(D["T"][L][R])
