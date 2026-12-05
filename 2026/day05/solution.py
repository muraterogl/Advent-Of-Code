import sys
sys.setrecursionlimit(100000)

with open('input.txt') as f:
    buttons = f.read().split()

def do_exec(i, e):
    if e[1] == "*":
        return str(int(i) * int(e[2]))
    elif e[1] == "/":
        return str(int(i) // int(e[2]))
    elif e[1] == "o":
        return oct(int(i))[2:]
    elif e[1] == "b":
        return str(int(i) // 10)
    elif e[2] == "-":
        return i.replace(e[1], e[4])
    else:
        return str(int(i + e[1]))


seen1 = set()
seen2 = set()
result1 = 0
result2 = 0

def solve1(x, depth):
    global result1

    if x not in seen1:
        seen1.add(x)
        result1 += int(x)

    if depth == 3:
        return

    for e in buttons:
        new_x = do_exec(x, e)
        solve1(new_x, depth + 1)

def solve2(x):
    global result2
    
    if len(x)>4:
        return

    if x not in seen2:
        seen2.add(x)
        result2 += int(x)
    else:
        return

    for e in buttons:
        new_x = do_exec(x, e)
        solve2(new_x)

solve1("0", 0)
solve2("0")

print(result1, result2)
