import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    heap = []
    people = 0
    t = 0
    out = []
    for i in range(2, 2 + 3 * N, 3):
        a, b, c = data[i], data[i + 1], data[i + 2]
        t = max(t, a)
        while people + c > K:
            end, d = heappop(heap)
            t = max(t, end)
            people -= d
        people += c
        heappush(heap, (t + b, c))
        out.append(t)
    print("\n".join(map(str, out)))


main()
