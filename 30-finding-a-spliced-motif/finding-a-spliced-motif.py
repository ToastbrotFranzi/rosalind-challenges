from read_fasta import FASTAReader
from pathlib import Path

path = Path("rosalind_sseq.txt")

seq = FASTAReader(path).read_fasta_as_list()

full_seq = seq[0]
subsequence = seq[1]

pos_subseq = 0
output = []
last_i = 0
for i, nt in enumerate(full_seq):
    if len(subsequence) == pos_subseq:
        break
    if (
        nt == subsequence[pos_subseq]
        and len(subsequence) >= pos_subseq
        and last_i < i - 1
    ):
        output.append(str(i + 1))
        pos_subseq += 1
        last_i = i

print(" ".join(output))
