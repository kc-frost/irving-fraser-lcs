# generator.py
# Generates strings to be used for testing

import random

def generate_strings(n, s, target_lcs, seed):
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