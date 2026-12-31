import numpy as np

N = int(input())
a = np.array(input().split(), dtype=np.int64)
b = np.array(input().split(), dtype=np.int64)

ans = 0
for k in range(29):
    T = 1 << k
    x = np.sort(a % (2 * T))
    y = np.sort(b % (2 * T))

    def at_least(value):
        # x + y が value 以上の組の数
        return int((N - np.searchsorted(y, value - x)).sum())

    count = at_least(T) - at_least(2 * T) + at_least(3 * T)
    if count % 2 == 1:
        ans |= T
print(ans)
