with open("input.txt") as f:
    lines = f.read().splitlines()

DIRECTIONS = {1, -1, 1j, -1j}

TILES = {
    "#": set(),
    ".": {1, -1, 1j, -1j},
    "|": {1j, -1j},
    "-": {1, -1},
    "F": {1, 1j},
    "7": {-1, 1j},
    "L": {1, -1j},
    "J": {-1, -1j},
}

COSTS = [
    (TILES[tile], cost)
    for tile, cost in zip("|-F7LJ", [2, 3, 5, 7, 11, 13])
]

grid = {
    x + y * 1j: TILES[tile]
    for y, row in enumerate(lines)
    for x, tile in enumerate(row.strip())
}

for part in (1, 2):
    previous_grid = {}

    while previous_grid != grid:
        previous_grid = grid.copy()

        for position, directions in grid.items():
            if len(directions) <= 2:
                continue

            # Keep only directions connected to neighboring tiles.
            connected = {
                direction
                for direction in directions
                if -direction in grid.get(position + direction, ())
            }

            # Find connections to tiles with exactly two directions.
            valid_neighbors = {
                direction
                for direction in connected
                if len(grid[position + direction]) == 2
            }

            if len(valid_neighbors) == 2:
                connected = valid_neighbors

            elif part == 2 and len(valid_neighbors) == 1 and len(connected) > 2:
                # Follow the pipe until reaching a tile with more than two directions.
                forward = position + next(iter(valid_neighbors))
                backward = position

                while len(grid[forward]) == 2:
                    next_direction = next(
                        iter(grid[forward] - {backward - forward})
                    )
                    forward, backward = forward + next_direction, forward

                connected.discard(forward - position)

            grid[position] = connected

    result = sum(
        cost * (1 + 1000 * position.real + position.imag)
        for position, directions in grid.items()
        for tile_directions, cost in COSTS
        if directions == tile_directions
    )

    print(int(result))
