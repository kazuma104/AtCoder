import sys
from bisect import bisect_left
input = sys.stdin.readline

N, Q = map(int, input().split())
works = [tuple(map(int, input().split())) for _ in range(N)]
D = [int(input()) for _ in range(Q)]

ans = [-1] * Q
skip = list(range(Q + 1))  # まだ決まっていない人を探すため


def find(i):
    while skip[i] != i:
        skip[i] = skip[skip[i]]
        i = skip[i]
    return i


for S, T, X in sorted(works, key=lambda w: w[2]):  # 近い順
    end = bisect_left(D, T - X)
    i = find(bisect_left(D, S - X))
    while i < end:
        ans[i] = X
        skip[i] = i + 1  # 次からは飛ばす
        i = find(i + 1)
print("\n".join(map(str, ans)))
