import math
from itertools import permutations

sample = "A B C D E F"
n = 3

input_list = sample.split(" ")


def gen_strings(alpha_set, n):
    def gen_strings_helper(str_so_far, n_remaining):
        if n_remaining == 0:
            all_strings.append(str_so_far)
            return
        for c in alpha_set:
            gen_strings_helper(str_so_far + c, n_remaining - 1)

    all_strings = []
    gen_strings_helper("", n)
    return all_strings


print("\n".join(sorted(gen_strings(input_list, n))))
