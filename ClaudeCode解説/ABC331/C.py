from bisect import bisect_right
from itertools import accumulate

N = int(input())
A = list(map(int, input().split()))
B = sorted(A)
total = [0] + list(accumulate(B))
print(*[total[N] - total[bisect_right(B, a)] for a in A])
