from Bio.SeqIO.FastaIO import SimpleFastaParser
from pathlib import Path
from typing import Dict, List


class FASTAReader:
    def __init__(self, data: Path):
        self.data = data
        self.nucleotides = ["A", "G", "C", "T"]

    def _validate_sequence(self, dna_seq: str) -> bool:
        dna_seq_upper = dna_seq.upper()
        for nuc in dna_seq_upper:
            if nuc not in self.nucleotides:
                return False
        return True

    def read_fasta_as_dict(self) -> Dict:
        fasta_dict = {}
        with open(self.data) as handle:
            for title, seq in SimpleFastaParser(handle):
                fasta_dict[title] = seq
        return fasta_dict

    def read_fasta_as_full_list(self) -> List:
        with open(self.data) as file:
            return [line.rstrip() for line in file]

    def read_fasta_as_list(self) -> List:
        with open(self.data) as handle:
            return [seq for _, seq in SimpleFastaParser(handle)]
