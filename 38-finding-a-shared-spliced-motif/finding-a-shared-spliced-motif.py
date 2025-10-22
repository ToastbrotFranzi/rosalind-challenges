from read_fasta import FASTAReader
from pathlib import Path


def longest_common_subsequence(seq1, seq2):
    """
    Find the longest common subsequence of two strings using dynamic programming.

    Returns the LCS string.
    """
    m, n = len(seq1), len(seq2)

    # Create a 2D table to store lengths of LCS
    # dp[i][j] = length of LCS of seq1[0:i] and seq2[0:j]
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Phase 1: Fill the table
    # Build up the solution by comparing all positions
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if seq1[i - 1] == seq2[j - 1]:
                # Characters match: extend the LCS from previous diagonal
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                # Characters don't match: take the best from left or top
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Phase 2: Backtrack to reconstruct the actual LCS
    result = []
    i, j = m, n

    while i > 0 and j > 0:
        if seq1[i - 1] == seq2[j - 1]:
            # This character is part of the LCS
            result.append(seq1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            # The LCS came from the top cell
            i -= 1
        else:
            # The LCS came from the left cell
            j -= 1

    # Reverse because we built it backwards
    return ''.join(reversed(result))

path = Path("rosalind_lcsq.txt")
seqs = FASTAReader(path).read_fasta_as_list()
seq1 = seqs[0]
seq2 = seqs[1]

result = longest_common_subsequence(seq1, seq2)
print(result)