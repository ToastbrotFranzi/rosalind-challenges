from Bio.SeqIO.FastaIO import SimpleFastaParser
from pathlib import Path
from typing import Dict

# sample_data = """>Rosalind_6404
# CCTGCGGAAGATCGGCACTAGAATAGCCAGAACCGTTTCTCTGAGGCTTCCGGCCTTCCCTCCCACTAATAATTCTGAGG
# >Rosalind_5959
# CCATCGGTAGCGCATCCTTAGTCCAATTAAGTCCCTATCCAGGCGCTCCGCCGAAGGTCTATATCCATTTGTCAGCAGACACGC
# >Rosalind_0808
# CCACCCTCGTGGTATGGCTAGGCATTCAGGAACCGGAGAACGCTTCAGACCAGCCCGGACTGGGAACCTGCGGGCAGTAGGTGGAAT"""

FILEPATH = Path("rosalind_gc.txt")
NUCLEOTIDES = ["A", "G", "C", "T"]


def validate_sequence(dna_seq: str) -> bool:
    dna_seq_upper = dna_seq.upper()
    for nuc in dna_seq_upper:
        if nuc not in NUCLEOTIDES:
            return False
    return dna_seq_upper


# read data line by line & and add to dict
def read_data(filepath=FILEPATH) -> Dict:
    fasta_dict = {}
    with open(filepath) as handle:
        for title, seq in SimpleFastaParser(handle):
            fasta_dict[title] = seq
    return fasta_dict


def count_gc_in_seq(sequence: str) -> int:
    count_g = sequence.count("G")
    count_c = sequence.count("C")
    return count_c + count_g


# for each value calculate GC in %
def calculate_gc_content(sequence: str) -> float:
    # get len(seq)
    len_seq = len(sequence)

    # get GC count
    gc_count = count_gc_in_seq(sequence)
    return (gc_count / len_seq) * 100


# get max value and name of  seq
def main():
    data = read_data(FILEPATH)
    max_value = 0
    max_name = None
    for key, value in data.items():
        gc_content = calculate_gc_content(value)
        if gc_content > max_value:
            max_value = gc_content
            max_name = key
    print(max_name)
    print("%.6f" % max_value)


if __name__ == "__main__":
    main()
