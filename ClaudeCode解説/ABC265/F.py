import numpy as np

N, D = map(int, input().split())
P = list(map(int, input().split()))
Q = list(map(int, input().split()))
MOD = 998244353
S = D + 1
dp = np.zeros((S, S), dtype=np.int64)
dp[0, 0] = 1
for p, q in zip(P, Q):
    c = abs(p - q)
    if c > 2 * D:
        dp[:] = 0
        break
    # down[a][b] = dp[a][b] + dp[a-1][b-1] + dp[a-2][b-2] + …
    down = dp.copy()
    for a in range(1, S):
        down[a, 1:] += down[a - 1, :-1]
    # up[a][b+c] = dp[a][b] + dp[a-1][b+1] + …（b がマイナスの所も c 個用意する）
    up = np.zeros((S, S + c + 1), dtype=np.int64)
    up[:, c:c + S] = dp
    for a in range(1, S):
        up[a, :-1] += up[a - 1, 1:]

    new = up[:, :S].copy()  # 間にある場合
    if c + 1 < S:
        new[c + 1:] -= up[:S - c - 1, c + 1:c + 1 + S]
    if c + 1 < S:
        new[1:, c + 1:] += down[:-1, :S - c - 1]  # p の外側
        new[c + 1:, 1:] += down[:S - c - 1, :-1]  # q の外側
    dp = new % MOD
print(int(dp.sum() % MOD))
