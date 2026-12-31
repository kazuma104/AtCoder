import numpy as np

N, M = map(int, input().split())
balls = [tuple(map(int, input().split())) for _ in range(M)]
MOD = 998244353
dp = np.zeros((N + 1, M + 1), dtype=np.int64)
dp[0, 0] = -1  # 空集合（要素を 1 つ加えるごとに符号が変わる）
for i in range(1, N + 1):
    # start[l] = i を含むボールで、左端が l のものの数
    start = [0] * (N + 2)
    for l, r in balls:
        if l <= i <= r:
            start[l] += 1
    add = 0  # i を含み、j を含まないボールの数
    total = np.zeros(M + 1, dtype=np.int64)
    for j in range(i - 1, -1, -1):
        add += start[j + 1]
        total[add:] -= dp[j, :M + 1 - add]
    dp[i] = total % MOD

ans = 0
for c in range(1, M + 1):
    ans += int(dp[1:, c].sum() % MOD) * M * pow(c, MOD - 2, MOD)
print(ans % MOD)
