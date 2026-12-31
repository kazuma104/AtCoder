import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, K = data[0], data[1]
A = []
p = 2
for _ in range(N):
    A.append(data[p + 1:p + 1 + data[p]])
    p += 1 + data[p]
for a, c in zip(A, data[p:]):
    if K <= len(a) * c:
        print(a[(K - 1) % len(a)])
        break
    K -= len(a) * c
