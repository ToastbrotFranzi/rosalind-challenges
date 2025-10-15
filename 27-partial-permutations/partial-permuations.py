from math import factorial

n = 97
k = 9


def partial_permutation(n, k):
    return (factorial(n)) / factorial(n - k)


print(int(partial_permutation(n, k) % 1000000))
