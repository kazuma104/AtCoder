import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N = data[p]
        A = data[p + 1:p + 1 + 2 * N]
        p += 1 + 2 * N
        heap = [-A[0]]
        ans = 0
        for k in range(N):
            if k > 0:
                heappush(heap, -A[2 * k - 1])
                heappush(heap, -A[2 * k])
            ans -= heappop(heap)
        print(ans)


main()
