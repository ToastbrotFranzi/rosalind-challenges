from pathlib import Path


FILEPATH = Path("rosalind_rna.txt")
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


def replace_Thymin_with_Uracil(sequence: str):
    return sequence.replace("T", "U")


def main():
    sequence = read_sequence().strip()
    if validate_sequence(sequence):
        print(replace_Thymin_with_Uracil(sequence))


if __name__ == "__main__":
    main()
