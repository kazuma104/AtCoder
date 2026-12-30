import numpy as np

N, L = map(int, input().split())
A = list(map(int, input().split()))
# before[k][l] = 残りが m - 1 組のときの、取れる組の個数の平均
before = np.zeros((N + 3, L + 1))
for m in range(1, N + 1):
    now = np.zeros((N + 3, L + 1))
    for k in range(m, -1, -1):
        u = 2 * m - k
        x = np.zeros(L + 1)
        if k > 0:
            x[1:] += k / u * (1 + before[k - 1][1:])
        if k < m:
            p = (u - k) / u
            x[1:] += p / (u - 1) * (1 + before[k][1:])
            x[2:] += p * k / (u - 1) * (1 + before[k][1:-1])
            x[1:] += p * (u - 2 - k) / (u - 1) * now[k + 2][:-1]
        now[k] = x
    before = now
print(before[0][L] * sum(A) / N)
