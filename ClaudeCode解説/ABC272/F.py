import numpy as np

N = int(input())
S = input()
T = input()
rank = np.frombuffer((S + T).encode(), dtype=np.uint8).astype(np.int64)
index = np.arange(N)
length = 1
while length < N:
    # length 文字先の順位（S と T のそれぞれの中で回す）
    ahead = (index + length) % N
    second = np.concatenate([rank[:N][ahead], rank[N:][ahead]])
    key = rank * (2 * N + 256) + second
    # 同じ値には同じ番号を付ける
    order = np.argsort(key, kind="stable")
    ordered = key[order]
    new = np.empty(2 * N, dtype=np.int64)
    new[order] = np.concatenate([[0], np.cumsum(ordered[1:] != ordered[:-1])])
    rank = new
    length *= 2
s_rank = np.sort(rank[:N])
print(int(np.searchsorted(s_rank, rank[N:], side="right").sum()))
