import sys
import numpy as np

MOD = 998244353
data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M, T = data[:3].tolist()
table = data[3:].reshape(M, T + 2)

SIZE = 32
while SIZE < T + 1:
    SIZE *= 2
P = np.zeros((M, SIZE), dtype=np.int64)  # P[i][d] = 長さ d の道の数
P[:, 1:T + 1] = table[:, 2:]
# 両方の向き
start = np.concatenate([table[:, 0], table[:, 1]]) - 1
end = np.concatenate([table[:, 1], table[:, 0]]) - 1
PP = np.concatenate([P, P])

dp = np.zeros((N, SIZE), dtype=np.int64)
dp[0, 0] = 1
saved = {}  # 長さごとの、P の FFT


def to_int(x, length):
    return np.rint(np.fft.irfft(x, length)).astype(np.int64) % MOD


def solve(l, r):
    if l > T:
        return
    length = r - l
    if length == 32:  # 短いので直接計算
        for t in range(l + 1, r):
            k = t - l
            values = dp[start, l:t] * PP[:, k:0:-1] % MOD
            np.add.at(dp[:, t], end, values.sum(axis=1))
            dp[:, t] %= MOD
        return
    m = (l + r) // 2
    solve(l, m)

    # 前半から後半への影響
    if length not in saved:
        saved[length] = (np.fft.rfft(P[:, :length] >> 15), np.fft.rfft(P[:, :length] & 32767))
    P1, P0 = saved[length]
    D1 = np.fft.rfft(dp[:, l:m] >> 15, length)
    D0 = np.fft.rfft(dp[:, l:m] & 32767, length)
    high = np.zeros_like(D1)
    middle = np.zeros_like(D1)
    low = np.zeros_like(D1)
    for i in range(2 * M):
        u, v, e = start[i], end[i], i % M
        high[v] += D1[u] * P1[e]
        middle[v] += D1[u] * P0[e] + D0[u] * P1[e]
        low[v] += D0[u] * P0[e]
    result = to_int(high, length) * pow(2, 30, MOD) + to_int(middle, length) * 32768 + to_int(low, length)
    dp[:, m:r] = (dp[:, m:r] + result[:, m - l:]) % MOD
    solve(m, r)


solve(0, SIZE)
print(int(dp[0, T]))
