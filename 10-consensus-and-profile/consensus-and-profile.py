from Bio.SeqIO.FastaIO import SimpleFastaParser
from collections import Counter
from typing import List

FILEPATH = "rosalind_cons.txt"


def read_data(filepath=FILEPATH) -> List:
    with open(filepath) as handle:
        return [seq for _, seq in SimpleFastaParser(handle)]


def main():
    data = read_data()
    length = len(data[0])
    consensus = []
    dict_nt_counts = {nt: [] for nt in "ATGC"}

    for i in range(length):
        column = [seq[i] for seq in data]
        counts = Counter(column)  # count nucleotides at position i
        consensus.append(counts.most_common(1)[0][0])
        for nt in "ATGC":
            dict_nt_counts[nt].append(str(counts.get(nt, 0)))

    print("".join(consensus))
    for nt in "ATGC":
        print(f"{nt}: {' '.join(dict_nt_counts[nt])}")


if __name__ == "__main__":
    main()
