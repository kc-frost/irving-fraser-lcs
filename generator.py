# generator.py
# Generates strings to be used for testing

import random
import argparse

def generate_strings(n, s, target_lcs, seed=None):
    # validations
    if not n > 0:
        raise ValueError("n has to be at least 1!")
    if not 1 <= s <= 26:
        raise ValueError("s has to be between 0 and 26!")
    if target_lcs > 100 or target_lcs < 0:
        raise ValueError("target_lcs has to be a valid percentage!")

    rng = random.Random(seed)

    # limit alphabet size
    alphabet = "abcdefghijklmnopqrstuvwxyz"[:s]

    lcs_len = n * target_lcs // 100
    lcs_pattern = [rng.choice(alphabet) for _ in range(lcs_len)]

    remaining_characters = n - lcs_len
    A = lcs_pattern.copy()
    B = lcs_pattern.copy()
    C = lcs_pattern.copy()

    insert_randomly(A, remaining_characters, alphabet, rng)
    insert_randomly(B, remaining_characters, alphabet, rng)
    insert_randomly(C, remaining_characters, alphabet, rng)

    return "".join(A), "".join(B), "".join(C)

def insert_randomly(word, n, alphabet, rng: random.Random):
    for _ in range(n):
        random_letter = rng.choice(alphabet)
        position = rng.randint(0, len(word))

        word.insert(position, random_letter)

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument("n", type=int)
    ap.add_argument("s", type=int)
    ap.add_argument("lcs", type=int)
    ap.add_argument("--seed", type=int, default=None)

    args = ap.parse_args()

    print(generate_strings(args.n, args.s, args.lcs, args.seed))