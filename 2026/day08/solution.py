from math import isqrt

with open("input.txt") as f:
    lines = f.read().splitlines()
    
def char_at(n, seed):
    m = len(seed)

    while n >= m:
        i = (isqrt(1 + 8 * (n - m)) - 1) // 2

        block_start = m + i * (i + 1) // 2
        offset = n - block_start

        # Follow the character back to its source position
        n = 2 * i - offset

    return seed[n]

seed = lines[0].split()[-1]
start = int(lines[1].split()[-1])
length = int(lines[2].split()[-1])

for x in [0, 100000000000000]:
    print(''.join(char_at(start+x - 1 + j, seed) for j in range(length)))
