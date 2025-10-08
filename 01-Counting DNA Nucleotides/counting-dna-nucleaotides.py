from typing import Dict
from pathlib import Path
from collections import Counter


FILEPATH = Path("rosalind_dna.txt")
NUCLEOTIDES = ["A", "G", "C", "T"]


def read_sequence():
    with open(FILEPATH, "r") as file:
        file_content = file.read()
    return file_content


def validate_sequence(dna_seq: str) -> bool:
    dna_seq_upper = dna_seq.upper()
    for nuc in dna_seq_upper:
        if nuc not in NUCLEOTIDES:
            return False
    return True


def count_dna_nucleotides(dna_seq: str) -> Dict:
    return dict(Counter(dna_seq))


def main():
    sequence = read_sequence().strip()
    print(sequence)
    if validate_sequence(sequence):
        nucl_counts = count_dna_nucleotides(sequence)
        count_c = int(nucl_counts["C"])
        count_g = int(nucl_counts["G"])
        count_t = int(nucl_counts["T"])
        count_a = int(nucl_counts["A"])
        print(f"{count_a} {count_c} {count_g} {count_t}")
        return f"{count_a} {count_c} {count_g} {count_t}"


if __name__ == "__main__":
    main()
