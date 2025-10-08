import math

def binom_coef(n, k):
    return math.factorial(n) // (math.factorial(k) * math.factorial(n - k))

def binom_pmf(x, n, p):
    return binom_coef(n, x) * (p ** x) * ((1 - p) ** (n - x))

def prob_at_least_N(n, p, N):
    cdf = sum(binom_pmf(x, n, p) for x in range(N))
    return 1 - cdf

# Parameters
k = 7
N = 38

n = 2 ** k
p = 0.25

result = prob_at_least_N(n, p, N)
print(result)

