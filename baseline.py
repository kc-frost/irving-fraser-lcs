# baseline.py
# Baseline 3D dynamic programming solution for the longest common subsequence of three strings

import argparse


def baseline(A: str, B: str, C: str):
    n, m, p = len(A), len(B), len(C)
    T = [[[0 for k in range(p + 1)] for j in range(m + 1)] for i in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            for k in range(1, p + 1):
                if A[i - 1] == B[j - 1] and B[j - 1] == C[k - 1]:
                    T[i][j][k] = T[i - 1][j - 1][k - 1] + 1
                else:
                    T[i][j][k] = max(T[i - 1][j][k],
                                     T[i][j - 1][k],
                                     T[i][j][k - 1])

    return T[n][m][p]


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument("word", type=str, nargs=3,
                    metavar=('A', 'B', 'C'),
                    help="3 strings to use for LCS")

    args = ap.parse_args()

    A, B, C = args.word
    lcs = baseline(A, B, C)
    print(f"{"Words:":<6} ({A}, {B}, {C})")
    print(f"{"LCS:":<6} {lcs}")