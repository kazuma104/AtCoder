def main():
    N = int(input())
    words = sorted({input().strip() for _ in range(N)}, key=len, reverse=True)
    S = []
    for w in words:
        if not any(w in s for s in S):
            S.append(w)
    n = len(S)
    over = [[0] * n for _ in range(n)]
    for j, t in enumerate(S):
        m = len(t)
        fail = [0] * (m + 1)
        k = 0
        for i in range(1, m):
            while k and t[i] != t[k]:
                k = fail[k]
            if t[i] == t[k]:
                k += 1
            fail[i + 1] = k
        for i, s in enumerate(S):
            if i == j:
                continue
            k = 0
            for p in range(max(0, len(s) - m + 1), len(s)):
                c = s[p]
                while k and t[k] != c:
                    k = fail[k]
                if t[k] == c:
                    k += 1
            over[i][j] = k
    full = 1 << n
    dp = [-1] * (full * n)  # dp[集合 * n + 最後]
    for i in range(n):
        dp[(1 << i) * n + i] = 0
    for s in range(1, full):
        for i in range(n):
            x = dp[s * n + i]
            if x < 0:
                continue
            row = over[i]
            for j in range(n):
                if not s >> j & 1:
                    k = (s | 1 << j) * n + j
                    if x + row[j] > dp[k]:
                        dp[k] = x + row[j]
    print(sum(map(len, S)) - max(dp[(full - 1) * n:]))


main()
