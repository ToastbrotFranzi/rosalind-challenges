import re
import requests
from pathlib import Path
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

FILEPATH = Path("rosalind_mprt.txt")
MISSING = []
def read_data(path= FILEPATH):
    with open(path) as file:
        return [line.rstrip() for line in file]

def get_uniprot_fasta(accession):
    url = f'https://rest.uniprot.org/uniprotkb/{accession.split("_")[0]}.fasta'
    response = requests.get(url, verify=False)
    if response.status_code == 200:
        return "".join(response.text.splitlines()[1:])
    else:
        MISSING.append(accession)

def find_overlapping_matches(text):
    # Pattern with lookahead to get overlapping matches
    lookahead_pattern = r'(?=(N[^P][ST][^P]))'
    matches = []
    for match in re.finditer(lookahead_pattern, text):
        start = match.start(1)  # start of group (actual pattern)
        matched_text = match.group(1)
        matches.append(str(start+1))
    return matches

def main():
    access_codes = read_data()
    for access_code in access_codes:

        try:
            seq = get_uniprot_fasta(access_code)
            matches = find_overlapping_matches(seq)
            if matches:
                print(access_code)
                print(" ".join(matches))
        except Exception:
            continue

    print(MISSING)



if __name__ == "__main__":
    main()