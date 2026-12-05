# threshold_dc.py
# Divide and conquer (Hirschberg style) applied to the threshold algorithm

import argparse
import threshold as t

def last_row(A: str, NB, NC):
    # returns {m: [(j, k), ...]} for the last letter of A
    # each pair is the smallest prefix of B and C that gives a common subsequence of length m
    n = len(A)

    # col[m] = (row, pairs) for the most recent cell computed in column m
    # older cells are thrown away, which is where the space saving comes from
    col = {}

    for d in range(n):  # one diagonal per pass, same idea as threshold.py
        i, m = d, 0
        while i < n:
            i += 1
            m += 1

            # skip A[i]: reuse the cell directly above, if it was computed last diagonal
            row_above, above = col.get(m, (None, []))
            sigma = list(above) if row_above == i - 1 else []

            # use A[i]: push pairs from length m-1 to the next copy of this letter
            # (column 0 is always just (0, 0))
            prev_pairs = [(0, 0)] if m == 1 else col[m-1][1]
            for (j, k) in prev_pairs:
                nj = NB[A[i-1]][j]
                nk = NC[A[i-1]][k]
                if nj is not None and nk is not None:
                    sigma.append((nj, nk))

            # remove dominated pairs, same as threshold.py
            sigma.sort()
            reduced = []
            best_k = float('inf')
            for (j, k) in sigma:
                if k < best_k:
                    reduced.append((j, k))
                    best_k = k

            col[m] = (i, reduced)
            if not reduced:  # no match of this length, end the diagonal
                break

    # keep only the columns that actually reached the last row
    row = {0: [(0, 0)]}
    for m, (r, pairs) in col.items():
        if r == n and pairs:
            row[m] = pairs
    return row

def build_tables(A: str, B: str, C: str):
    # the alphabet covers all three strings so lookups never hit a missing letter
    alphabet = set(A) | set(B) | set(C)
    return t.build_occurrence_table(B, alphabet), t.build_occurrence_table(C, alphabet)

def lcs_string(A: str, B: str, C: str):
    # base cases: nothing to match, or A is a single letter
    if not A or not B or not C:
        return ""
    if len(A) == 1:
        return A if (A in B and A in C) else ""

    mid = len(A) // 2
    lb, lc = len(B), len(C)

    # forward pass: first half of A against B and C
    NB, NC = build_tables(A[:mid], B, C)
    F = last_row(A[:mid], NB, NC)

    # backward pass: second half of A, reversed, against reversed B and C
    right = A[mid:][::-1]
    NB, NC = build_tables(right, B[::-1], C[::-1])
    G = last_row(right, NB, NC)

    # find the split: a forward pair and a backward pair that fit together without overlapping
    best, bj, bk = 0, 0, 0
    for m1, fpairs in F.items():
        for m2, gpairs in G.items():
            if m1 + m2 <= best:
                continue  # can't beat what we already have
            for (j, k) in fpairs:
                for (j2, k2) in gpairs:
                    if j + j2 <= lb and k + k2 <= lc:
                        best, bj, bk = m1 + m2, j, k

    if best == 0:
        return ""

    # solve each side separately and join the answers
    return (lcs_string(A[:mid], B[:bj], C[:bk]) +
            lcs_string(A[mid:], B[bj:], C[bk:]))

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument("word", type=str, nargs=3,
                    metavar=('A', 'B', 'C'),
                    help="3 strings to use for LCS")


    args = ap.parse_args()

    A, B, C = args.word
    result = lcs_string(A, B, C)

    # cross-check the length against the normal threshold algorithm
    NB, NC = build_tables(A, B, C)
    expected = t.threshold(A, NB, NC)

    print(f"{'Words:':<10} ({A}, {B}, {C})")
    print(f"{'LCS:':<10} {result}")
    print(f"{'Length:':<10} {len(result)} (threshold.py: {expected})")