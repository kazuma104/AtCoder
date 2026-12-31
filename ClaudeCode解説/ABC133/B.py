from itertools import combinations
from math import isqrt

N, D = map(int, input().split())
X = [list(map(int, input().split())) for _ in range(N)]
ans = 0
for p, q in combinations(X, 2):
    s = sum((a - b) ** 2 for a, b in zip(p, q))
    if isqrt(s) ** 2 == s:
        ans += 1
print(ans)
