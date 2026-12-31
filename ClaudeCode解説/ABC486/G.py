import sys
from heapq import heappush, heappop


def solve(N, A, B):
    seen = [False] * N
    seen[0] = True
    order = [0]
    for v in order:
        for u in (A[v], B[v]):
            if not seen[u]:
                seen[u] = True
                order.append(u)
    if len(order) < N:
        return -1
    S, E, T = N, N + 1, N + 2  # 流れの始まり、終わりの頂点を選ぶ所、流れの終わり
    graph = [[] for _ in range(N + 3)]
    to, cap, cost = [], [], []

    def add(u, v, c, w):
        graph[u].append(len(to))
        to.append(v)
        cap.append(c)
        cost.append(w)
        graph[v].append(len(to))
        to.append(u)
        cap.append(0)
        cost.append(-w)

    more = [-2] * N
    more[0] += 1
    BIG = 1 << 30
    for v in range(N):
        for u in (A[v], B[v]):
            more[u] += 1
            if u != v:
                add(v, u, BIG, 1)
        add(v, E, BIG, 0)
    add(E, T, 1, 0)
    need = 0
    for v in range(N):
        if more[v] > 0:
            add(S, v, more[v], 0)
            need += more[v]
        elif more[v] < 0:
            add(v, T, -more[v], 0)
    total = 0
    h = [0] * (N + 3)  # ポテンシャル（始まりからの距離）
    came = [0] * (N + 3)  # 最短の道で、最後に通った辺
    SHIFT = 12
    while need:
        dist = [BIG] * (N + 3)
        done = [False] * (N + 3)
        dist[S] = 0
        heap = [S]
        while heap and not done[T]:
            z = heappop(heap)
            d = z >> SHIFT
            stack = [z & 4095]  # 距離 d の頂点は、ヒープに入れずに続けて調べる
            while stack:
                v = stack.pop()
                if done[v]:
                    continue
                done[v] = True
                y = d + h[v]
                for e in graph[v]:
                    if cap[e]:
                        u = to[e]
                        x = y + cost[e] - h[u]
                        if x < dist[u]:
                            dist[u] = x
                            came[u] = e
                            if x == d:
                                stack.append(u)
                            else:
                                heappush(heap, x << SHIFT | u)
        far = dist[T]
        if far == BIG:
            return -1
        for v in range(N + 3):
            h[v] += dist[v] if dist[v] < far else far
        # 見つけた道に、流せるだけ流す
        path = []
        v = T
        while v != S:
            path.append(came[v])
            v = to[came[v] ^ 1]
        f = min(cap[e] for e in path)
        for e in path:
            cap[e] -= f
            cap[e ^ 1] += f
        total += f * h[T]
        need -= f
    return 2 * N + total


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N = data[p]
        A = [x - 1 for x in data[p + 1:p + 1 + 2 * N:2]]
        B = [x - 1 for x in data[p + 2:p + 2 + 2 * N:2]]
        p += 1 + 2 * N
        print(solve(N, A, B))


main()
