import numpy as np

N, M = map(int, input().split())
near = [0] * N
for _ in range(M):
    a, b = map(int, input().split())
    near[a - 1] |= 1 << (b - 1)
    near[b - 1] |= 1 << (a - 1)
H = N // 2  # 前半の頂点の数


def count_parity(x):
    # それぞれの数の、1 のビットの個数の偶奇
    x = x.copy()
    for s in (32, 16, 8, 4, 2, 1):
        x ^= x >> s
    return x & 1


def signs(vertices):
    # 集合ごとの、中の辺の数の偶奇
    sets = np.arange(1 << len(vertices), dtype=np.int64)
    odd = np.zeros(len(sets), dtype=np.int64)
    first = vertices[0]
    for i, v in enumerate(vertices):
        lower = near[v] >> first & ((1 << i) - 1)  # v より前の、隣の頂点
        odd ^= (sets >> i & 1) & count_parity(sets & lower)
    return odd


front = list(range(H))
back = list(range(H, N))
A = np.arange(1 << H, dtype=np.int64)
link = np.zeros(1 << H, dtype=np.int64)  # m(A)
for i, v in enumerate(back):
    link |= count_parity(A & (near[v] & ((1 << H) - 1))) << i

SIZE = 1 << (N - H)
g = np.bincount(link, weights=1 - 2 * signs(front), minlength=SIZE).astype(np.int64)
width = 1
while width < SIZE:  # アダマール変換
    block = g.reshape(-1, 2, width)
    g = np.stack([block[:, 0] + block[:, 1], block[:, 0] - block[:, 1]], axis=1).reshape(-1)
    width *= 2
Z = int((g * (1 - 2 * signs(back))).sum())
print((2**N + Z) // 2 if M % 2 == 0 else (2**N - Z) // 2)
