from pathlib import Path


FILEPATH = Path("rosalind_prot.txt")

STOP_CODONS = ["UAA", "UAG", "UGA"]
START_CODON = ["AUG"]

rna_codon_dict = {
    "UUU": "F",
    "CUU": "L",
    "AUU": "I",
    "GUU": "V",
    "UUC": "F",
    "CUC": "L",
    "AUC": "I",
    "GUC": "V",
    "UUA": "L",
    "CUA": "L",
    "AUA": "I",
    "GUA": "V",
    "UUG": "L",
    "CUG": "L",
    "AUG": "M",
    "GUG": "V",
    "UCU": "S",
    "CCU": "P",
    "ACU": "T",
    "GCU": "A",
    "UCC": "S",
    "CCC": "P",
    "ACC": "T",
    "GCC": "A",
    "UCA": "S",
    "CCA": "P",
    "ACA": "T",
    "GCA": "A",
    "UCG": "S",
    "CCG": "P",
    "ACG": "T",
    "GCG": "A",
    "UAU": "Y",
    "CAU": "H",
    "AAU": "N",
    "GAU": "D",
    "UAC": "Y",
    "CAC": "H",
    "AAC": "N",
    "GAC": "D",
    "CAA": "Q",
    "AAA": "K",
    "GAA": "E",
    "CAG": "Q",
    "AAG": "K",
    "GAG": "E",
    "UGU": "C",
    "CGU": "R",
    "AGU": "S",
    "GGU": "G",
    "UGC": "C",
    "CGC": "R",
    "AGC": "S",
    "GGC": "G",
    "CGA": "R",
    "AGA": "R",
    "GGA": "G",
    "UGG": "W",
    "CGG": "R",
    "AGG": "R",
    "GGG": "G",
}


def read_sequence():
    with open(FILEPATH, "r") as file:
        file_content = file.read()
    return file_content


def main():
    seq = read_sequence().strip()
    protein_seq = ""
    seq_codons = [seq[i : i + 3] for i in range(0, len(seq), 3)]
    for codon in seq_codons:
        if codon not in (START_CODON and STOP_CODONS):
            protein_seq += rna_codon_dict[codon]
    print(protein_seq)


if __name__ == "__main__":
    main()
