with open('input.txt') as f:
    lines = f.read().split("\n")
    
trees = set()
result1 = 0
for h in range(len(lines)):
    for w in range(len(lines[h])):
        if lines[h][w] == "#":
            trees.add((h,w))
            
for tree in trees:
    y,x = tree
    for tree2 in trees:
        if tree != tree2:
            y2,x2 = tree2
            if x2 > x and y2 == y and (y+x2-x, x) in trees and (y+x2-x, x2) in trees:
                result1 += 1
                
result2 = 0
for tree in trees:
    y,x = tree
    for tree2 in trees:
        if tree != tree2:
            y2,x2 = tree2
            if x2 > x and y2<y and (y-x2+x, x+y2-y) in trees and (y2-x2+x, x2+y2-y) in trees:
                result2 += 1
result2 += result1
print(result1, result2)
