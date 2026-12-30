import numpy as np

N, X = map(int, input().split())
P = list(map(int, input().split()))
q = np.zeros(N + 1)
q[0] = 1
for i, p in enumerate(P):
    p /= 100
    q[1:i + 2] = q[1:i + 2] * (1 - p) + q[:i + 1] * p
    q[0] *= 1 - p
E = np.zeros(X + 1)
for x in range(1, X + 1):
    n = min(N, x)
    # k = 1 〜 n と、E[x-1] 〜 E[x-n]
    total = q[1:n + 1] @ E[x - n:x][::-1]
    E[x] = (1 + total) / (1 - q[0])
print(E[X])
