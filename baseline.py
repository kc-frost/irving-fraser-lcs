# baseline.py
# Baseline 3D dynamic programming solution for the longest common subsequence of three strings

def baseline(A: str, B: str, C: str):
    n, m, p = len(A), len(B), len(C)
    T = [[[0 for k in range(p+1)] for j in range(m+1)] for i in range(n+1)]

    for i in range(1, n+1):
        for j in range(1, m+1):
            for k in range(1, p+1):
                if A[i-1] == B[j-1] and B[j-1] == C[k-1]:
                    T[i][j][k] = T[i-1][j-1][k-1] + 1
                else:
                    T[i][j][k] = max(T[i-1][j][k],
                                     T[i][j-1][k],
                                     T[i][j][k-1])
    
    return T[n][m][p]