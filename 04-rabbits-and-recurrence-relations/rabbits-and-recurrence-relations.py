def rabbit_pairs(n: int, k: int) -> int:
    f = [1, 1]
    for i in range(2, n):
        f.append(f[i - 1] + k * f[i - 2])
    return f[-1]


n = 29  # months
k = 4  # pairs per mature pair
print(rabbit_pairs(n, k))
