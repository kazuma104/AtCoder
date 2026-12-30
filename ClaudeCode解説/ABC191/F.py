import numpy as np
from math import gcd

N = int(input())
A = list(map(int, input().split()))
low = min(A)
candidates = np.arange(1, int(max(A)**0.5) + 2)

group = {}  # 約数 d → d の倍数の最大公約数
for a in set(A):
    small = candidates[a % candidates == 0].tolist()
    for d in set(small + [a // d for d in small]):
        if d <= low:
            group[d] = gcd(group.get(d, 0), a)
print(sum(1 for d, g in group.items() if d == g))
