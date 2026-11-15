# threshold.py
# Python translation of irving and fraser's threshold algorithm

import argparse

def build_occurrence_table(S: str, alphabet):
    n = len(S)

    # the two variables below have theier type hints written out so pylance doesn't assume every slot is always None
    # (slots start as None but later hold ints). no effect on how the code runs

    # N[a][j] = first position after j in S where letter a appears, or None
    N: dict[str, list[int | None]] = {a: [None] * (n+1) for a in alphabet}

    # next_seen[a] = closest position of letter a seen so far while walking right to left
    next_seen: dict[str, int | None] = {a: None for a in alphabet}

    for j in range(n, -1, -1):
        # save next_seen before updating, so the answer is strictly after j
        for a in alphabet:
            N[a][j] = next_seen[a]
        # position 0 has no letter; S[j-1] because python is 0-indexed
        if j >= 1:
            next_seen[S[j-1]] = j

    return N

def threshold(A: str, NB, NC):
    n = len(A)
    best = 0  # length of lcs found so far
    d = -1    # d is the current diagonal

    # T[(i, m)] = list of (j, k) pairs, sorted by j
    # each pair is the smallest prefix of B and C that reaches lcs length m
    # using the first i letters of A. missing keys count as empty
    T = {}

    # outer loop: start a new diagonal each pass
    while True:
        d += 1
        i = d  # i is the row number in the tau table
        T[(i, 0)] = [(0, 0)]  # length 0 needs nothing from B or C
        m = 0  # m is the col number in the tau table

        # inner loop: walk down the diagonal, one cell at a time
        while True:
            # move diagonally to T[(i, m)]
            i += 1
            m += 1

            # brand-new column, so the row above hasn't been created yet
            if m > best:
                T[(i-1, m)] = []

            # group 1: skip A[i], keep the pairs from the row above
            # list() copies so T[(i-1, m)] isn't changed
            sigma = list(T.get((i-1, m), []))

            # group 2: use A[i], push each pair from length m-1
            # forward to the next copy of A[i] in B and in C
            for (j, k) in T.get((i-1, m-1), []):
                nj = NB[A[i-1]][j]  # A[i-1] because python is 0-indexed
                nk = NC[A[i-1]][k]

                # if either string has no later copy, this pair can't extend
                if nj is not None and nk is not None:
                    sigma.append((nj, nk))

            # remove dominated pairs
            # sorted by j, a pair survives only if its k beats every k kept so far
            sigma.sort()
            reduced = []
            best_k = float('inf')
            for (j, k) in sigma:
                if k < best_k:
                    reduced.append((j, k))
                    best_k = k
            T[(i, m)] = reduced

            # stop this diagonal if the set is empty (no match of length m)
            # or A has run out of letters
            if not T[(i, m)] or i == n:
                break

        # the last non-empty column on this diagonal was m-1
        if m-1 > best:
            best = m-1

        if i == n:
            break

    # if the last set is empty, the lcs is one shorter
    if not T.get((n, m), []):
        return m-1
    else:
        return m

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument("word", type=str, nargs=3,
                    metavar=('A', 'B', 'C'),
                    help="3 strings to use for LCS")

    args = ap.parse_args()

    A, B, C = args.word

    # alphabet covers all three strings so lookups never hit a missing letter
    alphabet = set(A) | set(B) | set(C)
    NB = build_occurrence_table(B, alphabet)
    NC = build_occurrence_table(C, alphabet)

    print(f"{'Words:':<6} ({A}, {B}, {C})")
    print(f"{'LCS:':<6} {threshold(A, NB, NC)}")