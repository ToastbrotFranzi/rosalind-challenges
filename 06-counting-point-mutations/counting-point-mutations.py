from pathlib import Path
from typing import List

FILEPATH = Path("rosalind_hamm.txt")


def read_sequences(filepath=FILEPATH) -> List:
    with open(filepath) as file:
        return [line.rstrip() for line in file]


def main():
    seqs = read_sequences()
    count = sum(1 for a, b in zip(seqs[0], seqs[1]) if a != b)
    print(count)


if __name__ == "__main__":
    main()
