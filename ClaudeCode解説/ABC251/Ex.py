import sys
import numpy as np
from math import comb


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M, K = data[:3]
    a = data[3::2]
    c = data[4::2]
    n = N - K
    B = 7**6
    small = [[comb(i, j) % 7 for j in range(7)] for i in range(7)]

    def binom(p, t):  # C(p, t) を 7 で割った余り
        result = 1
        while t > 0 or p > 0:
            result = result * small[p % 7][t % 7] % 7
            p //= 7
            t //= 7
        return result

    def prefix(p, x):  # C(p,0) + ... + C(p,x-1) を 7 で割った余り
        if x <= 0:
            return 0
        if p == 0:
            return 1
        low = sum(small[p % 7][:x % 7])
        return (prefix(p // 7, x // 7) * pow(2, p % 7, 7) + binom(p // 7, x // 7) * low) % 7

    # C(n の下 6 桁, t) の表
    table = np.array([1], dtype=np.int64)
    rest = n
    for _ in range(6):
        digit = np.array(small[rest % 7], dtype=np.int64)
        table = np.outer(digit, table).ravel() % 7
        rest //= 7
    multiples = [(table * k % 7).astype(np.int32) for k in range(7)]

    answer = np.zeros(K, dtype=np.int64)
    end = 0
    for m in range(M - 1):
        end += c[m]
        k = (a[m] - a[m + 1]) % 7
        # x = end-K+1 〜 end の F(x) が必要（j = K-1 〜 0）
        start = end - K + 1
        F = np.zeros(K, dtype=np.int32)
        s = max(start, 0)
        if s <= end:
            # F(s), F(s+1), ... : 最初の値に C(n,s), C(n,s+1), ... を足していく
            values = np.empty(end - s + 1, dtype=np.int32)
            values[0] = prefix(n, s)
            t = s
            while t < end:
                block, low = divmod(t, B)
                length = min(B - low, end - t)
                part = multiples[binom(n // B, block)][low:low + length]
                values[t - s + 1:t - s + 1 + length] = part
                t += length
            F[s - start:] = np.cumsum(values, dtype=np.int32) % 7
        answer += k * F[::-1]
    answer = (answer + a[-1] * pow(2, n, 7)) % 7
    print(*answer.tolist())


main()
