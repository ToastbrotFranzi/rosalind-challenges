import math
from collections import Counter

seq = "CTTCCGGACCCACAAGTGATTGAGATTATAGGGGTACATCTACTGTAGATACTCTTCAGCCTTGGCAATATTTCAAGCTGTCTCCTCTCGCTTT"
arr = [
    float(x)
    for x in "0.059 0.147 0.180 0.252 0.316 0.365 0.434 0.493 0.586 0.640 0.685 0.735 0.779 0.868 0.911".split(
        " "
    )
]


def random_string_probabilities(seq, arr):
    counts = Counter(seq)
    n_gc = int(counts["G"] + counts["C"])
    n_at = int(counts["A"] + counts["T"])

    result = []
    for x in arr:
        log_prob = (n_gc * math.log10(x / 2)) + (n_at * math.log10((1 - x) / 2))
        result.append(round(log_prob, 3))
    return [str(r) for r in result]


print(" ".join(random_string_probabilities(seq, arr)))
