def main():
    N, M = map(int, input().split())
    S = [input() for _ in range(N)]
    MOD = 998244353
    # f[l][r] = 行 l 〜 r-1 の、今見ている桁から後ろの方法の数
    f = [[1 if r - l <= 1 else 0 for r in range(N + 1)] for l in range(N + 1)]
    for c in range(M - 1, -1, -1):
        new = [[0] * (N + 1) for _ in range(N + 1)]
        for l in range(N + 1):
            g = [0] * (N + 1)
            g[l] = 1
            for digit in "0123456789":
                for r in range(N - 1, l - 1, -1):  # 数字は 1 回ずつなので、後ろから
                    if g[r] == 0:
                        continue
                    for e in range(r + 1, N + 1):
                        if S[e - 1][c] != "?" and S[e - 1][c] != digit:
                            break
                        g[e] = (g[e] + g[r] * f[r][e]) % MOD
            new[l] = g
        f = new
    print(f[0][N])


main()
