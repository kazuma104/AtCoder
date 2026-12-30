from math import comb


def main():
    N, M, B, W = map(int, input().split())
    MOD = 998244353
    C = [[comb(n, k) % MOD for k in range(51)] for n in range(51)]
    black = [comb(n, B) % MOD for n in range(N * M + 1)]
    white = [comb(n, W) % MOD for n in range(N * M + 1)]
    f = [[0] * (M + 1) for _ in range(N + 1)]
    ans = 0
    for i in range(1, N + 1):
        for j in range(1, M + 1):
            total = black[i * j]
            cj = C[j]
            for a in range(1, i + 1):
                s = 0
                fa = f[a]  # f[i][j] はまだ 0 なので、足しても問題ない
                for b in range(1, j + 1):
                    s += cj[b] * fa[b]
                total -= C[i][a] * (s % MOD)
            f[i][j] = total % MOD
            ways = C[N][i] * C[M][j] % MOD * f[i][j] % MOD
            ans += ways * white[(N - i) * (M - j)]
    print(ans % MOD)


main()
