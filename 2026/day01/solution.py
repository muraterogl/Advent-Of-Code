from collections import Counter
from math import prod

with open('input.txt') as f:
    lines = f.read().split("\n")
    
id_counts = Counter(lines)

result1 = prod(int(element) for element, count in id_counts.most_common(3))
result2 = prod(int(element) for element, count in id_counts.most_common()[:-4:-1])

print(result1, result2)
