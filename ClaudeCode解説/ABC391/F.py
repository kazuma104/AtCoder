import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    A = sorted(data[2:2 + N], reverse=True)
    B = sorted(data[2 + N:2 + 2 * N], reverse=True)
    C = sorted(data[2 + 2 * N:], reverse=True)

    def item(i, j, k):
        a, b, c = A[i], B[j], C[k]
        return (-(a * b + b * c + c * a), i, j, k)

    heap = [item(0, 0, 0)]
    for _ in range(K):
        value, i, j, k = heappop(heap)
        if k + 1 < N:
            heappush(heap, item(i, j, k + 1))
        if k == 0:
            if j + 1 < N:
                heappush(heap, item(i, j + 1, 0))
            if j == 0 and i + 1 < N:
                heappush(heap, item(i + 1, 0, 0))
    print(-value)


main()
