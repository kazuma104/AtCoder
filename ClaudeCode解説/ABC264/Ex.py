def main():
    N = int(input())
    P = [0, 0] + list(map(int, input().split())) if N > 1 else [0, 0]
    MOD = 998244353
    LIMIT = 19
    depth = [0] * (N + 1)
    # f[h][v] と、子の値の合計 s[h][v]
    f = [[0] * (N + 1) for _ in range(LIMIT + 1)]
    s = [[0] * (N + 1) for _ in range(LIMIT + 1)]
    ans = 0
    out = []
    for k in range(1, N + 1):
        depth[k] = depth[P[k]] + 1 if k > 1 else 1
        if depth[k] <= LIMIT:
            v = k
            h = 1
            x = 1  # f[h][v] の増えた分
            f[1][k] = 1
            while v != 1 and x:
                p = P[v]
                total = s[h]
                others = total[p] - (f[h][v] - x)  # ほかの子の値の合計
                total[p] = (total[p] + x) % MOD
                x = x * others % MOD
                h += 1
                f[h][p] = (f[h][p] + x) % MOD
                v = p
            if v == 1:
                ans = (ans + x) % MOD
        out.append(ans)
    print("\n".join(map(str, out)))


main()
