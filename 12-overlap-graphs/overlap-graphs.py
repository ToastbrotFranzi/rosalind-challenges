from Bio.SeqIO.FastaIO import SimpleFastaParser
from pathlib import Path

FILEPATH = Path("rosalind_grph.txt")

def read_fasta(filepath=FILEPATH):
    with open(filepath) as handle:
        return {title: seq for title, seq in SimpleFastaParser(handle)}

def main():
    data = read_fasta()
    # Create dicts of first 3 and last 3 nucleotides slices
    first_nts = {k: v[:3] for k, v in data.items()}
    last_nts = {k: v[-3:] for k, v in data.items()}

    # Find all pairs (name, name2) where last 3 nts of name2 == first 3 nts of name and names differ
    overlaps = [(name2, name)
                for name, fseq in first_nts.items()
                for name2, lseq in last_nts.items()
                if name != name2 and fseq == lseq]

    for item in overlaps:
        print(*item)

if __name__ == "__main__":
    main()
