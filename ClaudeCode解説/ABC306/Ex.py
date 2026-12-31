import numpy as np


def main():
    MOD = 998244353
    N, M = map(int, input().split())
    adjacent = [0] * N
    for _ in range(M):
        a, b = map(int, input().split())
        adjacent[a - 1] |= 1 << (b - 1)
        adjacent[b - 1] |= 1 << (a - 1)
    full = 1 << N
    # 連結成分の個数の偶奇から、g(T) = (-1)^(c(T)+1)
    near = [0] * full  # T の頂点の隣を全部合わせたもの
    sign = [-1] * full
    for T in range(1, full):
        low = T & -T
        near[T] = near[T ^ low] | adjacent[low.bit_length() - 1]
        part = low  # 一番小さい頂点の連結成分
        while True:
            more = part | near[part] & T
            if more == part:
                break
            part = more
        sign[T] = -sign[T ^ part]
    g = np.array(sign, dtype=np.int64)
    size = np.zeros(full, dtype=np.int64)
    for i in range(N):
        size += np.arange(full) >> i & 1

    def zeta(a):  # 部分集合の合計
        for i in range(N):
            t = a.reshape(-1, 2, 1 << i)
            t[:, 1] += t[:, 0]
        return a % MOD

    def mobius(a):
        for i in range(N):
            t = a.reshape(-1, 2, 1 << i)
            t[:, 1] -= t[:, 0]
        return a % MOD

    G = [zeta(np.where(size == k, g, 0)) for k in range(N + 1)]
    f = np.where(size == 0, 1, 0)
    F = [zeta(f.copy())]
    for k in range(1, N + 1):
        total = np.zeros(full, dtype=np.int64)
        for j in range(1, k + 1):
            total = (total + G[j] * F[k - j]) % MOD
        f = np.where(size == k, mobius(total), 0)
        F.append(zeta(f.copy()))
    print(int(f[-1]))


main()
