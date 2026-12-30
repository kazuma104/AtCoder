from bisect import bisect_right
from itertools import accumulate

N, S, L = map(int, input().split())
X = [0] + list(accumulate(map(int, input().split())))
S -= 1
ans = 0
for l in range(S + 1):
    a = X[S] - X[l]
    if a > L:
        continue
    b = max(L - 2 * a, (L - a) // 2)
    r = bisect_right(X, X[S] + b) - 1
    ans = max(ans, r - l + 1)
print(ans)
