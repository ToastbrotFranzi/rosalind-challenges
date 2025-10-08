k = 26
m = 17
n = 21

sum = k + n + m

# Probabilities of dominant phenotype per pair type
prob_dom = {
    "AA_AA": 1.0,
    "AA_Aa": 1.0,
    "AA_aa": 1.0,
    "Aa_Aa": 0.75,
    "Aa_aa": 0.5,
    "aa_aa": 0.0,
}


def main():
    # Calculate probability for each pair type (unordered pairs)
    p_AA_AA = (k / sum) * ((k - 1) / (sum - 1)) if k > 1 else 0
    p_AA_Aa = 2 * (k / sum) * (m / (sum - 1))
    p_AA_aa = 2 * (k / sum) * (n / (sum - 1))
    p_Aa_Aa = (m / sum) * ((m - 1) / (sum - 1)) if m > 1 else 0
    p_Aa_aa = 2 * (m / sum) * (n / (sum - 1))
    p_aa_aa = (n / sum) * ((n - 1) / (sum - 1)) if n > 1 else 0

    probability = (
        p_AA_AA * prob_dom["AA_AA"]
        + p_AA_Aa * prob_dom["AA_Aa"]
        + p_AA_aa * prob_dom["AA_aa"]
        + p_Aa_Aa * prob_dom["Aa_Aa"]
        + p_Aa_aa * prob_dom["Aa_aa"]
        + p_aa_aa * prob_dom["aa_aa"]
    )

    print("%.5f" % probability)


if __name__ == "__main__":
    main()
