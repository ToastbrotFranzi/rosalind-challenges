from read_fasta import FASTAReader
from pathlib import Path


path = Path("rosalind_kmp.txt")
seq = FASTAReader(path).read_fasta_as_list()[0]

def compute_failure_array(s):
    """
    Compute the KMP failure array for string s.

    P[k] is the length of the longest proper suffix of s[0:k+1]
    that is also a prefix of s.
    """
    n = len(s)
    P = [0] * n

    # P[0] is always 0 by convention
    # Start checking from position 1
    for k in range(1, n):
        # Start with the previous failure value
        j = P[k - 1]

        # Try to extend the match
        while j > 0 and s[k] != s[j]:
            # If mismatch, fall back to the previous potential match
            j = P[j - 1]

        # If we found a match, increment the length
        if s[k] == s[j]:
            j += 1

        P[k] = j

    return P

failure_array = compute_failure_array(seq)
print(' '.join(map(str, failure_array)))