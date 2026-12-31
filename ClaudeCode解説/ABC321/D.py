from bisect import bisect_right
from itertools import accumulate

N, M, P = map(int, input().split())
A = list(map(int, input().split()))
B = sorted(map(int, input().split()))
total = [0] + list(accumulate(B))
ans = 0
for a in A:
    k = bisect_right(B, P - a)
    ans += a * k + total[k] + P * (M - k)
print(ans)
