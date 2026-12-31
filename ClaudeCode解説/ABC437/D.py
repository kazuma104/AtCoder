from bisect import bisect_right
from itertools import accumulate

N, M = map(int, input().split())
A = list(map(int, input().split()))
B = sorted(map(int, input().split()))
total = [0] + list(accumulate(B))
T = total[M]
ans = 0
for a in A:
    k = bisect_right(B, a)
    s = total[k]
    ans += a * k - s + (T - s) - a * (M - k)
print(ans % 998244353)
