import sys
from functools import reduce
from operator import xor


def main():
    N, K = map(int, input().split())
    A = list(map(int, input().split()))
    base = 0
    if K > N - K:
        base = reduce(xor, A)
        K = N - K
    best = 0

    def dfs(start, rest, value):  # start 番目以降から、あと rest 個選ぶ
        nonlocal best
        if rest == 0:
            best = max(best, value)
        elif rest == 1:
            for i in range(start, N):
                x = value ^ A[i]
                if x > best:
                    best = x
        else:
            for i in range(start, N - rest + 1):
                dfs(i + 1, rest - 1, value ^ A[i])

    dfs(0, K, base)
    print(best)


main()
