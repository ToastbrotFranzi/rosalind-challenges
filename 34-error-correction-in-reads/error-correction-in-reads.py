from read_fasta import FASTAReader
from pathlib import Path


path = Path("rosalind_corr.txt")


def reverse_complement(sequence: str):
    dict = {"A": "T", "T": "A", "C": "G", "G": "C"}
    reverse_dna = ""
    for nt in sequence:
        reverse_dna += dict[nt]

    return reverse_dna[::-1]


def find_incorrect_seqs(seqs):
    incorrect_seqs = []
    for i, seq in enumerate(seqs):
        subset = seqs[:i] + seqs[i + 1 :]
        if seq not in subset and seq not in seq_rc:
            incorrect_seqs.append(seq)
    return incorrect_seqs

def hamming_distance(s1, s2):
    """Calculate Hamming distance between two strings"""
    if len(s1) != len(s2):
        return float('inf')
    return sum(c1 != c2 for c1, c2 in zip(s1, s2))

if __name__ == "__main__":
    seqs = FASTAReader(path).read_fasta_as_list()
    seq_rc = [reverse_complement(s) for s in seqs]
    all_seq = list(dict.fromkeys(seq_rc + seqs))
    print(all_seq)
    incorrect_seqs = find_incorrect_seqs(seqs)
    correct_seqs = list(set(all_seq) - set(incorrect_seqs))
    # Find corrections
    corrections = []
    for incorrect in incorrect_seqs:
        # Check Hamming distance with all correct sequences
        for correct in correct_seqs:
            if hamming_distance(incorrect, correct) == 1:
                corrections.append(f"{incorrect}->{correct}")
                break

    print("\n".join(corrections))
