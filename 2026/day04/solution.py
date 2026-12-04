with open('input.txt') as f:
    lines = f.read().split("\n")
    
result1 = 0
result2 = 0
for line in lines+["".join(lines)]:
    for i in range(len(line)):
        all_same = True
        for j in range(i+1):
            if len(set(line[j::i+1].replace("?",""))) > 1:
                all_same = False
            #print(line[j::i+1])
        if all_same:
            result1 += i+1
            result2 = i+1
            #print(i+1)
            break
            
print(result1-result2, result2)
