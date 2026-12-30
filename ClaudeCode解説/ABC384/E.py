import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, X, P, Q = data[:5]
    w = W + 2
    S = [0] * w
    for i in range(H):
        S += [0] + data[5 + i * W:5 + (i + 1) * W] + [0]
    S += [0] * w
    seen = [s == 0 for s in S]  # まわりは、行けないマス
    v = P * w + Q
    power = 0
    seen[v] = True
    heap = [(0, v)]
    mine = S[v]
    S[v] = 0
    power = mine
    while heap:
        s, v = heappop(heap)
        if s * X >= power:
            break
        power += s
        for u in (v - 1, v + 1, v - w, v + w):
            if not seen[u]:
                seen[u] = True
                heappush(heap, (S[u], u))
    print(power)


main()
