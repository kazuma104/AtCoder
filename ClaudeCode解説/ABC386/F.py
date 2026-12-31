def main():
    K = int(input())
    S = input()
    T = input()
    n, m = len(S), len(T)
    STEP = 1000

    def run(i, j):  # S の i、T の j から、同じ間進んだ後の i
        while i < n and j < m and S[i:i + STEP] == T[j:j + STEP]:
            i += STEP
            j += STEP
        while i < n and j < m and S[i] == T[j]:
            i += 1
            j += 1
        return min(i, n)

    far = {0: run(0, 0)}
    for _ in range(K):
        new = {}
        for d, i in far.items():
            for e, k in ((d, i + 1), (d - 1, i + 1), (d + 1, i)):
                k = min(k, n, m - e)
                if k >= 0 and k > new.get(e, -1):
                    new[e] = k
        far = {d: run(i, i + d) for d, i in new.items()}
    print("Yes" if far.get(m - n) == n else "No")


main()
