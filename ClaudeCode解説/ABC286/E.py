import sys
import numpy as np
input = sys.stdin.readline

N = int(input())
A = np.array(input().split(), dtype=np.int64)
BIG = 10**12
INF = 10**18
dist = np.full((N, N), INF, dtype=np.int64)
for i in range(N):
    row = np.frombuffer(input().strip().encode(), dtype=np.uint8) == ord("Y")
    dist[i, row] = BIG - A[row]
for k in range(N):
    dist = np.minimum(dist, dist[:, k:k + 1] + dist[k:k + 1, :])
for _ in range(int(input())):
    u, v = map(int, input().split())
    d = int(dist[u - 1, v - 1])
    if d > INF // 2:
        print("Impossible")
    else:
        flights = -(-d // BIG)  # 切り上げ
        print(flights, flights * BIG - d + int(A[u - 1]))
