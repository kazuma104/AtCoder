import numpy as np

MOD = 998244353
N, M = map(int, input().split())
A = list(map(int, input().split())) + [1]
total = sum(A)
ways = np.zeros(total + 1, dtype=np.int64)
ways[0] = 1
for a in A:
    ways[a:] = (ways[a:] + ways[:-a]) % MOD
size = 1 << (2 * total).bit_length()
rfft, irfft = np.fft.rfft, np.fft.irfft
w1, w2 = rfft(ways >> 15, size), rfft(ways & 32767, size)
dp = np.zeros(total + 1, dtype=np.int64)  # 繰り上がりごとの個数
dp[0] = 1
while M > 0:
    f1, f2 = rfft(dp >> 15, size), rfft(dp & 32767, size)
    high = np.rint(irfft(f1 * w1, size)).astype(np.int64) % MOD
    mid = np.rint(irfft(f1 * w2 + f2 * w1, size)).astype(np.int64) % MOD
    low = np.rint(irfft(f2 * w2, size)).astype(np.int64) % MOD
    new = ((high * (1 << 15) + mid) % MOD * (1 << 15) + low) % MOD
    part = new[M & 1:2 * total + 1:2]
    dp = np.zeros(total + 1, dtype=np.int64)
    dp[:len(part)] = part[:total + 1]
    M >>= 1
print(int(dp[0]))
