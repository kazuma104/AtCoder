import sys
from bisect import bisect_left
input = sys.stdin.readline

N, Q = map(int, input().split())
A = sorted(map(int, input().split()))
total = [0]
for a in A:
    total.append(total[-1] + a)
for _ in range(Q):
    x = int(input())
    k = bisect_left(A, x)
    low = x * k - total[k]
    high = (total[N] - total[k]) - x * (N - k)
    print(low + high)
