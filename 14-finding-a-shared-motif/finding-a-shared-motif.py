from Bio.SeqIO.FastaIO import SimpleFastaParser

FILEPATH = "rosalind_lcsm.txt"


def read_data(filepath=FILEPATH):
    with open(filepath) as handle:
        return [seq for _, seq in SimpleFastaParser(handle)]


def all_substrings_of_length(s, length):
    return {s[i : i + length] for i in range(len(s) - length + 1)}


def longest_common_substring(seqs):
    # Binary search boundaries
    min_len, max_len = 0, min(len(s) for s in seqs)
    result = ""

    while min_len <= max_len:
        mid = (min_len + max_len) // 2
        # Get all substrings of length mid for the first sequence
        common_substrings = all_substrings_of_length(seqs[0], mid)

        for seq in seqs[1:]:
            substrings = all_substrings_of_length(seq, mid)
            common_substrings = common_substrings.intersection(substrings)
            if not common_substrings:
                break

        if common_substrings:
            # Found common substrings of length mid, try longer length
            result = common_substrings.pop()  # Take one substring
            min_len = mid + 1
        else:
            # No common substring of this length, try shorter lengths
            max_len = mid - 1

    return result


def main():
    seqs = read_data()
    print(longest_common_substring(seqs))


if __name__ == "__main__":
    main()
