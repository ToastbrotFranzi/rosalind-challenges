from read_fasta import FASTAReader

fasta_file = "rosalind_splc.txt"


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

seqs = FASTAReader(fasta_file).read_fasta_as_list()

base_seq = seqs[0]


def rna_into_protein(seq: str) -> str:
    protein_seq = ""
    seq_codons = [seq[i : i + 3] for i in range(0, len(seq), 3)]
    for codon in seq_codons:
        if codon not in (START_CODON and STOP_CODONS):
            protein_seq += rna_codon_dict[codon]
    return protein_seq


def replace_thymin_with_uracil(sequence: str):
    return sequence.replace("T", "U")


def main():
    new_base_seq = base_seq
    for seq in seqs[1:]:
        new_base_seq = new_base_seq.replace(seq, "")
    rna_seq = replace_thymin_with_uracil(new_base_seq)
    protein_seq = rna_into_protein(rna_seq)
    print(protein_seq)


if __name__ == "__main__":
    main()
