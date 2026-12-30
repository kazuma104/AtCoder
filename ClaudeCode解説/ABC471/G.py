import sys
import numpy as np


def main():
    data = sys.stdin.buffer.read().split()
    N, K, seed, M = map(int, data[:4])
    A = np.empty(N, dtype=np.int64)
    A[:M] = np.array(data[4:4 + M], dtype=np.int64)
    V = np.array(data[4 + M:], dtype=np.float64)
    if N > M:
        n = N - M
        state = np.empty(n, dtype=np.uint64)
        state[0] = seed
        mask = (1 << 64) - 1
        a, c = 6364136223846793005, 2026081520260815  # m 個先へ進む式
        m = 1
        while m < n:
            k = min(m, n - m)
            state[m:m + k] = state[:k] * np.uint64(a) + np.uint64(c)
            a, c = a * a & mask, (a * c + c) & mask
            m *= 2
        low = np.uint64((1 << 32) - 1)
        x = (((state >> np.uint64(18)) ^ state) >> np.uint64(27)) & low
        r = state >> np.uint64(59)
        y = ((x >> r) + (x << (np.uint64(32) - r))) & low
        A[M:] = (y % np.uint64(K)).astype(np.int64)
    single = np.bincount(A, minlength=K).astype(np.float64)
    pairs = np.bincount(A[:-1] * K + A[1:], minlength=K * K).reshape(K, K)
    # 答えの周波数の形。Σ c[a] V[a + k] は、共役を掛ける
    total = np.conj(np.fft.rfft(single)) * np.fft.rfft(V)
    index = np.arange(K)
    double = np.concatenate((V, V))
    B = 256
    for s in range(0, K, B):  # 差 d をまとめて計算する
        d = np.arange(s, min(s + B, K))[:, None]
        c = pairs[index, (index + d) % K].astype(np.float64)
        w = V * double[index + d]
        total -= (np.conj(np.fft.rfft(c)) * np.fft.rfft(w)).sum(axis=0)
    ans = np.rint(np.fft.irfft(total, K)).astype(np.int64)
    print("\n".join(map(str, ans.tolist())))


main()
