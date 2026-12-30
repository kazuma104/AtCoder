import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, start = data[:3]
    back = [[] for _ in range(N + 1)]
    rest = [0] * (N + 1)  # 後手の番：まだ決まっていない行き先の数
    for i in range(3, 3 + 3 * M, 3):
        a, b, c = data[i:i + 3]
        back[b].append((a, c))
        rest[a] += 1
    first = [-1] * (N + 1)  # 先手の番の値
    second = [-1] * (N + 1)  # 後手の番の値
    largest = [0] * (N + 1)
    heap = []
    for v in range(1, N + 1):
        if rest[v] == 0:
            heap.append((0, v, 0))
            heap.append((0, v, 1))
    heap.sort()
    while heap:
        d, v, turn = heappop(heap)
        if turn == 0:  # 先手の番の値が決まる
            if first[v] >= 0:
                continue
            first[v] = d
            for u, c in back[v]:  # 1 つ前は後手の番
                largest[u] = max(largest[u], d + c)
                rest[u] -= 1
                if rest[u] == 0:
                    heappush(heap, (largest[u], u, 1))
        else:
            second[v] = d
            for u, c in back[v]:  # 1 つ前は先手の番
                if first[u] < 0:
                    heappush(heap, (d + c, u, 0))
    print(first[start] if first[start] >= 0 else "INFINITY")


main()
