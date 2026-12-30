import sys
import numpy as np

SIZE = 1000


def cost(a, b):  # 並べ替えた a について、b のそれぞれとの差の合計
    total = np.zeros(len(a) + 1, dtype=np.int64)
    np.cumsum(a, out=total[1:])
    p = np.searchsorted(a, b)  # b より小さい a の個数
    return b * (2 * p - len(a)) + total[-1] - 2 * total[p]


def whole(A, B):  # かたまりの個数 c ごとの、A の先頭 c 個のかたまりと、B の先頭 j 個の合計
    order = np.argsort(B)
    B_sorted = B[order]
    one = np.zeros(len(B), dtype=np.int64)
    prefix = np.zeros(len(B) + 1, dtype=np.int64)
    for c in range(len(A) // SIZE + 1):
        yield c, prefix
        block = np.sort(A[c * SIZE:(c + 1) * SIZE])
        if len(block) < SIZE:
            break
        one[order] = cost(block, B_sorted)
        prefix[1:] += np.cumsum(one)


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
A, B = data[1:N + 1], data[N + 1:2 * N + 1]
K = int(data[2 * N + 1])
X, Y = data[2 * N + 2::2], data[2 * N + 3::2]
ans = np.zeros(K, dtype=np.int64)
for c, prefix in whole(A, B):
    q = np.flatnonzero(X // SIZE == c)
    ans[q] += prefix[Y[q]]
for c, prefix in whole(B, A):
    q = np.flatnonzero(Y // SIZE == c)
    ans[q] += prefix[X[q]] - prefix[X[q] // SIZE * SIZE]


def sort_blocks(A):  # かたまりごとに、(大きさの順に並べた番号, 値)
    result = []
    for s in range(0, N + 1, SIZE):
        order = np.argsort(A[s:s + SIZE])
        result.append((order, A[s:s + SIZE][order]))
    return result


sorted_a, sorted_b = sort_blocks(A), sort_blocks(B)
for q, (x, y) in enumerate(zip(X.tolist(), Y.tolist())):
    order, value = sorted_a[x // SIZE]
    a = value[order < x % SIZE]
    order, value = sorted_b[y // SIZE]
    b = value[order < y % SIZE]
    ans[q] += cost(a, b).sum()
print("\n".join(map(str, ans.tolist())))
