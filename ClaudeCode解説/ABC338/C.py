import numpy as np

N = int(input())
Q = list(map(int, input().split()))
A = list(map(int, input().split()))
B = list(map(int, input().split()))
most = min(q // a for q, a in zip(Q, A) if a > 0)
x = np.arange(most + 1)  # 料理 A の人数
y = np.full(most + 1, 10**9)  # 料理 B の人数
for q, a, b in zip(Q, A, B):
    if b > 0:
        y = np.minimum(y, (q - a * x) // b)
print((x + y).max())
