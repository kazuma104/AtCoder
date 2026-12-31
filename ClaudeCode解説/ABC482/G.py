import sys
import numpy as np

MOD = (1 << 31) - 1


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    rng = np.random.default_rng()
    p = 1
    for _ in range(int(data[0])):
        N, M = int(data[p]), int(data[p + 1])
        A = data[p + 2:p + 2 + N]
        edges = data[p + 2 + N:p + 2 + N + 2 * M].reshape(M, 2) - 1
        p += 2 + N + 2 * M
        sign = np.zeros((N, N), dtype=np.int64)
        sign[edges[:, 0], edges[:, 1]] = 1
        sign[edges[:, 1], edges[:, 0]] = -1
        owner = np.repeat(np.arange(N), A)  # 写しが、どの頂点のものか
        S = len(owner)
        # noise[x][v] = 写し x と、相手の頂点 v への辺の乱数
        noise = rng.integers(1, MOD, (S, N))[:, owner]
        T = noise * noise.T % MOD * sign[owner][:, owner] % MOD
        rank = 0
        for j in range(S):
            rows = np.flatnonzero(T[rank:, j])
            if len(rows) == 0:
                continue
            i = rank + int(rows[0])
            if i != rank:
                T[[rank, i]] = T[[i, rank]]
            pivot = T[rank, j:] * pow(int(T[rank, j]), -1, MOD) % MOD
            rest = T[rank + 1:, j:]
            rest -= rest[:, :1] * pivot  # 2^62 くらいまでなので、あふれない
            rest %= MOD
            rank += 1
        print(rank // 2)


main()
