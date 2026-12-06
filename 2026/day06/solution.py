from collections import defaultdict, Counter
import re
import random
import math
import sys

with open('input.txt') as f:
    lines = f.read().split("\n")
    
connections = defaultdict(set)

for line in lines:
    a, *bs = re.findall(r'\d+', line)
    for b in bs:
        connections[a].add(b)
        connections[b].add(a)
        
corners = [k for k, vals in connections.items() if len(vals)==2]
distances = [{} for _ in range(len(corners))]

for i, corner in enumerate(corners):
    q = [(corner, 0)]
    while q:
        current, current_dist = q.pop(0)
        if current in distances[i]:
            continue
        distances[i][current] = current_dist
        for neighboor in connections[current]:
            q.append((neighboor, current_dist+1))

# print(corners)
# print(distances[2])
center = [k for k,v in distances[0].items() if all(v==d[k] for d in distances)]
if center:
    result1 = center[0]
    print(result1)
    
# coordinates = {'1':(11,20), '2':(10,22), '3':(12,20)}
# final_id = '7'
coordinates = {'1':(47,30), '2':(29,59), '3':(56,35)}
final_id = '2026'
distances2 = {}
for i, (y,x) in coordinates.items():
    q = [(i, 0)]
    seen = set()
    while q:
        current, current_dist = q.pop(0)
        if current in seen:
            continue
        seen.add(current)
        if current == final_id:
            distances2[i] = current_dist
            break
        for neighboor in connections[current]:
            q.append((neighboor, current_dist+1))
            
random_coordinate = random.choice(list(coordinates))
ry,rx = coordinates[random_coordinate]
rdist = distances2[random_coordinate]
for yy in range(ry-rdist, ry+rdist+1):
    for xx in range(rx-rdist, rx+rdist+1):
        if all(abs(yy-y)+abs(xx-x)==distances2[i] for i, (y,x) in coordinates.items()):
            print(",".join(map(str, (yy,xx))))
            sys.exit(0)

    
