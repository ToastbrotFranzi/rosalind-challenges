from Bio.SeqIO.FastaIO import SimpleFastaParser
import re
from pathlib import Path

FILEPATH = Path("rosalind_orf.txt")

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

PATTERN_START = r"(?=(AUG.*))"
PATTERN_STOP = r"^.*?(UAG|UAA|UGA)"


def read_sequence(filepath=FILEPATH):
    with open(filepath) as handle:
        return [seq for _, seq in SimpleFastaParser(handle)][0]


def replace_Thymin_with_Uracil(sequence: str):
    return sequence.replace("T", "U")


def reverse_complement(sequence: str):
    dict = {"A": "T", "T": "A", "C": "G", "G": "C"}
    reverse_dna = ""
    for nt in sequence:
        reverse_dna += dict[nt]
    return reverse_dna[::-1]


def main():
    dna_seq = read_sequence().strip()
    dna_seq_reverse_complement = reverse_complement(dna_seq)

    all_aa_seq = []

    for seq in [dna_seq_reverse_complement, dna_seq]:
        rna_seq = replace_Thymin_with_Uracil(seq)
        rna_seq_regex = re.findall(PATTERN_START, rna_seq)

        for orf in rna_seq_regex:

            rna_codons = [orf[i : i + 3] for i in range(0, len(orf), 3)]
            aa_seq = ""
            if any(e in rna_codons for e in STOP_CODONS):
                for codon in rna_codons:
                    if codon in STOP_CODONS:
                        break
                    else:
                        aa_seq += rna_codon_dict[codon]

                all_aa_seq.append(aa_seq)

    #
    print("\n".join(list(dict.fromkeys(all_aa_seq))))


if __name__ == "__main__":
    main()
