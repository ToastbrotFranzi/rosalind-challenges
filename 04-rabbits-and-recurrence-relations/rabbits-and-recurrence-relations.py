def rabbit_pairs(n: int, k: int) -> int:
    F = [1, 1]
    for i in range(2, n):
        F.append(F[i-1] + k * F[i-2])
    return F[-1]

n = 29  # months
k = 4  # pairs per mature pair
print(rabbit_pairs(n, k))
