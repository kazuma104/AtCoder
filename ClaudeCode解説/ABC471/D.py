import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    Q, V = data[0], data[1]
    heap = []
    out = []
    p = 2
    for _ in range(Q):
        if data[p] == 1:
            heappush(heap, data[p + 1] - data[p + 2])  # 符号を逆にして入れる
            p += 3
        else:
            if heap:
                out.append(min(V, data[p + 1] - heappop(heap)))
            else:
                out.append(-1)
            p += 2
    print("\n".join(map(str, out)))


main()
