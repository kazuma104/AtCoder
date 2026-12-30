import sys
from functools import lru_cache
sys.setrecursionlimit(10**6)

N = int(input())
S = [input() for _ in range(N)]
total = [[0] * (N + 1) for _ in range(N + 1)]
for i in range(N):
    for j in range(N):
        total[i + 1][j + 1] = (total[i][j + 1] + total[i + 1][j] - total[i][j]
                               + (S[i][j] == "#"))


def count(a, b, c, d):  # a〜b-1 行、c〜d-1 列のブロックの数
    return total[b][d] - total[a][d] - total[b][c] + total[a][c]


@lru_cache(None)
def f(a, b, c, d):
    if count(a, b, c, d) == 0:
        return 0
    # 端の空の行と列を削る
    while count(a, a + 1, c, d) == 0:
        a += 1
    while count(b - 1, b, c, d) == 0:
        b -= 1
    while count(a, b, c, c + 1) == 0:
        c += 1
    while count(a, b, d - 1, d) == 0:
        d -= 1
    return g(a, b, c, d)


@lru_cache(None)
def g(a, b, c, d):  # ぴったりの大きさの長方形
    best = max(b - a, d - c)
    for i in range(a + 1, b - 1):
        if count(i, i + 1, c, d) == 0:  # 空の行で分ける
            best = min(best, f(a, i, c, d) + f(i + 1, b, c, d))
    for j in range(c + 1, d - 1):
        if count(a, b, j, j + 1) == 0:  # 空の列で分ける
            best = min(best, f(a, b, c, j) + f(a, b, j + 1, d))
    return best


print(f(0, N, 0, N))
