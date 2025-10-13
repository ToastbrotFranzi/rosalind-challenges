from read_fasta import FASTAReader
from pathlib import Path
from typing import List
from collections import namedtuple
from itertools import permutations

path = Path("rosalind_long.txt")
seqs = FASTAReader(path).read_fasta_as_list()


def overlap(a: str, b: str, min_length: int) -> int:
    """
    Returns length of longest suffix of 'a' matching prefix of 'b'
    with minimum length min_length. Returns 0 if no such overlap exists.
    """
    start = len(a) - min_length
    while start >= 0:
        if b.startswith(a[start:]):
            return len(a) - start
        start -= 1
    return 0


def shortest_superstring(reads: List[str]) -> str:
    """
    Constructs shortest superstring that contains all reads as substrings,
    assuming unique reconstruction possible by overlaps > half length.
    """
    min_overlap = (
        len(reads) // 2 + 1
    )  # Overlap must be more than half the string length
    reads = reads[:]  # copy list to modify
    while len(reads) > 1:
        max_i, max_j, max_olen = -1, -1, 0

        # Find pair with maximum overlap > half read length
        for i in range(len(reads)):
            for j in range(len(reads)):
                if i != j:
                    olen = overlap(reads[i], reads[j], min_overlap)
                    if olen > max_olen:
                        max_i, max_j, max_olen = i, j, olen

        # Merge the two reads with maximum overlap
        merged = reads[max_i] + reads[max_j][max_olen:]
        if max_j > max_i:
            reads.pop(max_j)
            reads.pop(max_i)
        else:
            reads.pop(max_i)
            reads.pop(max_j)
        reads.append(merged)

    return reads[0]


if __name__ == "__main__":
    print(shortest_superstring(seqs))
