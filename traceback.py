def traceback(A: str, B: str, C: str):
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


    ops = []
    letters = []
    i = len(A) - 1
    j = len(B) - 1
    k = len(C) - 1
    while i > 0 and j > 0 and k > 0:
        if A[i - 1] == B[j - 1] and B[j - 1] == C[k - 1]:
            ops.append("=")
            letters.append("=")
            i -= 1
            j -= 1
            k -= 1

        else:
            if T[i - 1][j][k] > T[i][j - 1][k]:
                if T[i - 1][j][k] > T[i][j][k - 1]:
                    ops.append("A")
                    letters.append(A[i - 1])
                    i -= 1
                else:
                    ops.append("C")
                    letters.append(C[k - 1])
                    k -= 1
            else:
                if T[i][j - 1][k] > T[i][j][k - 1]:
                    ops.append("B")
                    letters.append(B[j - 1])
                    j -= 1
                else:
                    ops.append("C")
                    letters.append(C[k - 1])
                    k -= 1
        #print(i, j, k)
    str= "".join(reversed(letters))
    str1 = "".join(reversed(ops))
    print("A: " ,A, "B: ",B, "C: ",C)
    print("Letters: " + str)
    print("Operations:" +str1)
    print("\n")
    return
