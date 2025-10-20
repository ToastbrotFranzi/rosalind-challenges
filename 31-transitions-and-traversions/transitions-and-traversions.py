from read_fasta import FASTAReader
from pathlib import Path

path = Path("rosalind_tran.txt")

seq = FASTAReader(path).read_fasta_as_list()
seq1 = seq[0]
seq2 = seq[1]
# transition substitutes purine for another or one pyrimdine for another (a <-> G or C <->T) ->
# transversion is the interchange of a purine for a pyrimidine base or vice versa (A<->C or A<->T, C<->G or G<->T)
transitions = [("A", "G"), ("C", "T"), ("G", "A"), ("T", "C")]
transversions = [
    ("A", "C"),
    ("A", "T"),
    ("G", "C"),
    ("G", "T"),
    ("C", "A"),
    ("T", "A"),
    ("C", "G"),
    ("T", "G"),
]

count_transitions = 0
count_transversions = 0

for i, nt in enumerate(seq1):
    nt2 = seq2[i]
    if nt == nt2:
        continue
    if (nt, nt2) in transitions:
        count_transitions += 1
    elif (nt, nt2) in transversions:
        count_transversions += 1

ratio = count_transitions / count_transversions

print("%.11f" % ratio)
