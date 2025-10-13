from read_fasta import FASTAReader

fasta_file = "rosalind_revp.txt"
seq = "".join(FASTAReader(fasta_file).read_fasta_as_list())


def reverse_complement(sequence: str):
    dict = {"A": "T", "T": "A", "C": "G", "G": "C"}
    reverse_dna = ""
    for nt in sequence:
        reverse_dna += dict[nt]

    return reverse_dna[::-1]


def main():
    result = []
    for idx, nuc in enumerate(seq):
        aa_pos = idx + 1
        slices_seq_list = []

        # slice by substring of 4-12 nucleotides
        for i in range(4, 13, 2):
            slices_seq_list.append(seq[int(idx) : int(idx + i)])

        slices_rc_list = [reverse_complement(s) for s in slices_seq_list]

        for i in range(0, len(slices_seq_list)):
            if slices_seq_list[i] == slices_rc_list[i]:
                if 4 <= len(slices_seq_list[i]) <= 12:
                    result.append(f"{aa_pos} {len(slices_seq_list[i])}")

    print("\n".join(list(dict.fromkeys(result))))


if __name__ == "__main__":
    main()
