from pathlib import Path
from Bio.SeqIO.FastaIO import SimpleFastaParser
from typing import List

path = Path("rosalind_kmer.txt")

# find each combination of 4 kmers
n = 4

def read_fasta_as_list(path) -> List:
    with open(path) as handle:
        return [seq for _, seq in SimpleFastaParser(handle)]

def gen_strings(n):
    input = ["A", "G", "C", "T"]
    def gen_strings_helper(str_so_far, n_remaining):
        if n_remaining == 0:
            all_strings[str_so_far] = []
            return
        for c in input:
            gen_strings_helper(str_so_far + c, n_remaining - 1)

    all_strings = {}
    gen_strings_helper("", n)
    return all_strings

seq = read_fasta_as_list(path)[0]
all_strings = gen_strings(n)

for i in range(0,n):
    for pos in range(0+i, len(seq)-(n-1), n):
        string = ""
        for j in range(0,n):
            string += seq[pos + j]
        try:
            all_strings[string].append(string)
        except Exception as e:
            raise e

sorted_result = {key: value for key, value in sorted(all_strings.items())}
result = [str(len(value)) for key, value in sorted_result.items()]


print(" ".join(result))
