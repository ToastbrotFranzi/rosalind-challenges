import math
from itertools import permutations

n = 6

all_int = [i for i in range(1, n + 1)]

# 1. print factorial (total number if permutations of length n)
print(math.factorial(n))

# 2. print list of all such permutations
for i in range(1, len(all_int) + 1):
    for p in permutations(all_int, i):
        if len("".join(map(str, p))) == n:
            print(" ".join(map(str, p)))
