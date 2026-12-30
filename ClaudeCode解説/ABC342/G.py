import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:N + 1]
    Q = data[N + 1]
    size = 1
    while size < N:
        size *= 2
    heaps = [[] for _ in range(2 * size)]
    cancelled = [False] * (Q + 1)
    MASK = (1 << 18) - 1
    out = []
    p = N + 2
    for q in range(1, Q + 1):
        t = data[p]
        if t == 1:
            l = data[p + 1] - 1 + size
            r = data[p + 2] + size
            # 小さい順のヒープなので、マイナスにする
            key = -(data[p + 3] << 18 | q)
            while l < r:
                if l & 1:
                    heappush(heaps[l], key)
                    l += 1
                if r & 1:
                    r -= 1
                    heappush(heaps[r], key)
                l >>= 1
                r >>= 1
            p += 4
        elif t == 2:
            cancelled[data[p + 1]] = True
            p += 2
        else:
            i = data[p + 1] - 1
            best = A[i]
            i += size
            while i:
                h = heaps[i]
                while h and cancelled[-h[0] & MASK]:
                    heappop(h)
                if h and -h[0] >> 18 > best:
                    best = -h[0] >> 18
                i >>= 1
            out.append(best)
            p += 2
    print("\n".join(map(str, out)))


main()
