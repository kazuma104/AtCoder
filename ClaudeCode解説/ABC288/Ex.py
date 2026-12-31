from math import comb


def main():
    N, M, X = map(int, input().split())
    MOD = 998244353

    s = []
    for t in range(N + 1):
        total = 0
        for b in range(29, -1, -1):
            if M >> b & 1:
                free = 1 << b
                low = (M & (free - 1)) + 1
                power_free = [1] * (t + 1)
                power_low = [1] * (t + 1)
                for i in range(t):
                    power_free[i + 1] = power_free[i] * free % MOD
                    power_low[i + 1] = power_low[i] * low % MOD
                for i in range(1, t + 1):  # このビットで自由になる数が i 個
                    if (t - i) % 2 == X >> b & 1:
                        total += comb(t, i) % MOD * power_free[i - 1] % MOD * power_low[t - i]
                now = t % 2  # 誰も自由にならないときの XOR
            else:
                now = 0
            if now != X >> b & 1:
                break
        else:
            total += 1  # 全部 M のとき
        s.append(total % MOD)

    w = [s]
    # sums[p][t] = 偶奇が p の k についての w(k, t) の合計
    sums = [s[:] + [0], [0] * (N + 2)]
    for k in range(1, N + 1):
        inv = pow(k, MOD - 2, MOD)
        odd = sums[(k - 1) % 2]
        even = sums[k % 2]
        new = [(odd[t + 1] + (M + 1) * even[t]) * inv % MOD for t in range(N - k + 1)]
        for t, x in enumerate(new):
            even[t] = (even[t] + x) % MOD
        w.append(new)
    print(w[N][0])


main()
