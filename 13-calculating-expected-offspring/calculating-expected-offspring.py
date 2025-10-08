input_counts = [17386, 17570, 17780, 17320, 18928, 19149]
prob_dom = [1.0, 1.0, 1.0, 0.75, 0.5, 0.0]


def main():
    overall_probability = sum(2 * k * p for k, p in zip(input_counts, prob_dom))
    print(f"{overall_probability:.1f}")


if __name__ == "__main__":
    main()
