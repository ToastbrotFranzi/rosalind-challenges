import math
from itertools import permutations

n = 5

all_int = [i for i in range(1, n + 1)]
all_int_orient = all_int.extend([1 * (-i) for i in all_int])


count = 0
values = []
for i in range(1, len(all_int) + 1):
    for p in permutations(all_int, i):
        if len(p) == n:
            if sum(p) != 0:
                all_pos = [abs(a) for a in p]
                if not len(all_pos) != len(set(all_pos)):
                    values.append(" ".join(map(str, p)))
                    count += 1

print(count)
print("\n".join(list(dict.fromkeys(values))))
