from pathlib import Path

FILEPATH = Path("rosalind_revc.txt")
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


def reverse_complement(sequence: str):
    len_seq = len(sequence)
    dict = {"A": "T", "T": "A", "C": "G", "G": "C"}
    reverse_dna = ""
    for nt in sequence:
        reverse_dna += dict[nt]

    return reverse_dna[::-1]


def main():
    sequence = read_sequence().strip()
    # sequence = "AAAACCCGGT"
    if validate_sequence(sequence):
        print(reverse_complement(sequence))


if __name__ == "__main__":
    main()
