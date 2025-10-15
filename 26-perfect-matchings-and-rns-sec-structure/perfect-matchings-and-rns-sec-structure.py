from read_fasta import FASTAReader
from pathlib import Path
from math import factorial
from collections import Counter

#
path = Path("rosalind_pmch.txt")
seq = FASTAReader(path).read_fasta_as_list()[0]


def rna_perfect_matchings(s):
    counts = Counter(s)
    return factorial(counts["A"]) * factorial(counts["C"])


print(rna_perfect_matchings(seq))
