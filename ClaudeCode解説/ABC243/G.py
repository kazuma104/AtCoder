from math import isqrt

LIMIT = 55000
f = [0, 1]
total = [0, 1]  # f の累積和
for y in range(2, LIMIT + 1):
    f.append(total[isqrt(y)])
    total.append(total[-1] + f[-1])

for _ in range(int(input())):
    root = isqrt(int(input()))
    print(sum((root - j * j + 1) * f[j] for j in range(1, isqrt(root) + 1)))
