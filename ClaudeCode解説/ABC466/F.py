import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, X = data[p], data[p + 1]
        heap = [(-(X + 1), 1)]  # (-長さ, 個数)
        for a in data[p + 2:p + 2 + N]:
            whole = 0
            while heap and -heap[0][0] > a:
                n, c = heappop(heap)
                q, r = divmod(-n, a)
                whole += q * c
                if r:
                    heappush(heap, (-r, c))
            if whole:
                heappush(heap, (-a, whole))
        p += 2 + N
        out.append(sum(c for n, c in heap) - 1)
    print("\n".join(map(str, out)))


main()
