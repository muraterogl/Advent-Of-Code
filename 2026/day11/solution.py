from math import inf

with open("input.txt") as f:
    lines = f.read().splitlines()

acc = 2026
for line in lines:
    _, _, a, _, b, *rest = line.split()
    should_run = True
    if rest:
        _,  _ , op, d = rest
        if op == ">" and acc <= int(d):
            should_run = False
        elif op == "<" and acc >= int(d):
            should_run = False
    
    if should_run:
        if a == "acc":
            acc += int(b)
        else:
            acc = int(a) - acc

print(acc)


def merge(intervals):
    if not intervals:
        return []

    intervals.sort()
    result = [intervals[0]]

    for lo, hi in intervals[1:]:
        prev_lo, prev_hi = result[-1]

        if lo <= prev_hi + 1:
            result[-1] = (prev_lo, max(prev_hi, hi))
        else:
            result.append((lo, hi))

    return result


def intersect(interval, allowed):
    lo = max(interval[0], allowed[0])
    hi = min(interval[1], allowed[1])

    if lo <= hi:
        return (lo, hi)

    return None


candidates = [(2026, 2026)]

for line in lines[::-1]:
    _, _, a, _, b, *rest = line.split()
    new_candidates = []

    for lo, hi in candidates:

        if a == "acc":
            executed = (lo - int(b), hi - int(b))
        else:
            executed = (int(a) - hi, int(a) - lo)

        if rest:
            _, _, op, d = rest
            d = int(d)

            if op == ">":
                x = intersect(executed, (d + 1, inf))
                if x:
                    new_candidates.append(x)

                x = intersect((lo, hi), (-inf, d))
                if x:
                    new_candidates.append(x)

            elif op == "<":
                x = intersect(executed, (-inf, d - 1))
                if x:
                    new_candidates.append(x)

                x = intersect((lo, hi), (d, inf))
                if x:
                    new_candidates.append(x)

        else:
            new_candidates.append(executed)

    candidates = merge(new_candidates)

print(sum(hi - lo + 1 for lo, hi in candidates))
