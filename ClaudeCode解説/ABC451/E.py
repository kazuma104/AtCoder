import sys
import numpy as np


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N = int(data[0])
    A = np.zeros((N, N), dtype=np.int64)
    p = 1
    for i in range(N - 1):
        k = N - 1 - i
        A[i, i + 1:] = A[i + 1:, i] = data[p:p + k]
        p += k
    INF = 10**9
    near = A[0].copy()  # 木までの一番近い距離
    near[0] = INF
    parent = np.zeros(N, dtype=np.int64)
    inside = np.zeros(N, dtype=bool)
    inside[0] = True
    for _ in range(N - 1):
        v = int(np.argmin(near))
        q = int(parent[v])
        if (A[v][inside] != (A[q] + near[v])[inside]).any():
            print("No")
            return
        inside[v] = True
        closer = A[v] < near
        closer &= ~inside
        near[closer] = A[v][closer]
        parent[closer] = v
        near[v] = INF
    print("Yes")


main()
