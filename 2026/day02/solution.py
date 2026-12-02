with open('input.txt') as f:
    lines = f.read().split("\n")
    
    
waypoint = "roygbvroygbv"
ranges = {}
for i in range(len(waypoint)//2):
    for j in range(i+1, i+len(waypoint)//2+1):
        ranges[(waypoint[i], waypoint[j])] = j-i

def result(program):
    result = 0
    current = "r"
    for c in program:
        result += ranges[(current, c)]
        current = c
    return result

print(result(lines[0]), result(sorted(lines[0], key=lambda x: -waypoint[1:].index(x))))
