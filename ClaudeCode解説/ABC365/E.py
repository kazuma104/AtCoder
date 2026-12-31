from itertools import accumulate
from operator import xor

N = int(input())
A = list(map(int, input().split()))
X = [0] + list(accumulate(A, xor))
ans = -sum(A)
for k in range(27):
    ones = sum(x >> k & 1 for x in X)
    ans += ones * (N + 1 - ones) << k
print(ans)
