import sys
from bisect import bisect_left
input = sys.stdin.readline


def lengths(A):
    tails = []
    result = []
    for a in A:
        k = bisect_left(tails, a)
        if k == len(tails):
            tails.append(a)
        else:
            tails[k] = a
        result.append(k + 1)
    return result


for _ in range(int(input())):
    N = int(input())
    A = list(map(int, input().split()))
    left = lengths(A)
    right = lengths([-a for a in reversed(A)])[::-1]
    L = max(left)
    ans = [t + 1 for t in range(N) if left[t] + right[t] - 1 == L]
    print(len(ans))
    print(*ans)
