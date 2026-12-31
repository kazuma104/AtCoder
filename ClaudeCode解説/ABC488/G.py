import sys
import numpy as np

MOD = 998244353


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    T = int(data[0])
    N, A = data[1::2].copy(), data[2::2].copy()
    ans = np.zeros(T, dtype=np.int64)
    who = np.arange(T)
    root = np.sqrt(A.astype(np.float64))
    floor_root = root.astype(np.int64)  # A <= 10^9 なので、切り捨ても正確
    P = np.zeros(T, dtype=np.int64)
    Q = np.ones(T, dtype=np.int64)
    sign = 1
    while len(who):
        # 整数の部分を取り出す
        k = (floor_root + P) // Q
        add = N * (N + 1) // 2 % MOD * k % MOD
        P = k * Q - P
        next_q = (A - P * P) // Q
        # r = floor(N √A)
        r = (N * root).astype(np.int64)
        gap = N * N * A - r * r  # あふれても、差は正しい
        r -= gap < 0
        gap = N * N * A - r * r
        r += gap >= 2 * r + 1
        m = (r - N * P) // Q  # floor(N α)
        add += N % MOD * (m % MOD) % MOD
        ans[who] += sign * add
        keep = (next_q > 0) & (m > 0)
        who, A, root, floor_root, P = who[keep], A[keep], root[keep], floor_root[keep], P[keep]
        N, Q = m[keep], next_q[keep]
        sign = -sign
    print("\n".join(map(str, (ans % MOD).tolist())))


main()
