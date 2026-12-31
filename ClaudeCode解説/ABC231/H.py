import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.read().split()))
    H, W, N = data[:3]
    INF = 10**18
    pieces = [(data[i] - 1, H + data[i + 1] - 1, data[i + 2]) for i in range(3, 3 + 3 * N, 3)]
    V = H + W
    cheap = [INF] * V  # 一番安い辺
    for a, b, c in pieces:
        cheap[a] = min(cheap[a], c)
        cheap[b] = min(cheap[b], c)

    # 辺 e の費用は c - m_a - m_b（マイナスなら得）
    graph = [[] for _ in range(H)]
    potential = [0] * V
    for a, b, c in pieces:
        cost = c - cheap[a] - cheap[b]
        graph[a].append((b, cost))
        potential[b] = min(potential[b], cost)
    partner = [-1] * V
    paid = [0] * V  # 列 b と組んでいる辺の費用

    ans = sum(cheap)
    while True:
        dist = [INF] * V
        before = [-1] * V
        via = [0] * V  # 使った辺の費用
        heap = []
        for a in range(H):
            if partner[a] < 0:
                dist[a] = -potential[a]
                heappush(heap, (dist[a], a))
        while heap:
            d, v = heappop(heap)
            if d > dist[v]:
                continue
            base = d + potential[v]
            if v < H:
                for b, cost in graph[v]:
                    if partner[v] != b:
                        new = base + cost - potential[b]
                        if new < dist[b]:
                            dist[b] = new
                            before[b] = v
                            via[b] = cost
                            heappush(heap, (new, b))
            elif partner[v] >= 0:  # 組をやめて、行に戻る
                a = partner[v]
                new = base - paid[v] - potential[a]
                if new < dist[a]:
                    dist[a] = new
                    before[a] = v
                    heappush(heap, (new, a))
        goal = -1
        best = 0
        for v in range(V):
            if dist[v] < INF:
                potential[v] += dist[v]
                if v >= H and partner[v] < 0 and potential[v] < best:
                    best = potential[v]
                    goal = v
        if goal < 0:  # もう得をしない
            break
        ans += best
        b = goal
        while b >= 0:  # 道に沿って組み直す
            a = before[b]
            next_b = before[a]
            partner[a] = b
            partner[b] = a
            paid[b] = via[b]
            b = next_b
    print(ans)


main()
