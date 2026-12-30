from bisect import bisect_right
from itertools import accumulate

N, M = map(int, input().split())
A = sorted(map(int, input().split()))
prefix = [0] + list(accumulate(A))


def total(x):
    k = bisect_right(A, x)  # x 以下の人数
    return prefix[k] + (N - k) * x


if prefix[N] <= M:
    print("infinite")
else:
    ok, ng = 0, A[-1]
    while ng - ok > 1:
        x = (ok + ng) // 2
        if total(x) <= M:
            ok = x
        else:
            ng = x
    print(ok)
