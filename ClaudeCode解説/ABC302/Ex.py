import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = [0] + data[1:2 * N + 1:2]
    B = [0] + data[2:2 * N + 1:2]
    graph = [[] for _ in range(N + 1)]
    for i in range(2 * N + 1, 4 * N - 1, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    parent = list(range(N + 1))
    size = [1] * (N + 1)
    ring = [0] * (N + 1)  # かたまりに輪があるか
    ans = [0] * (N + 1)
    history = [None] * (N + 1)
    above = [0] * (N + 1)
    now = 0
    stack = [1]
    while stack:
        v = stack.pop()
        if v > 0:  # 頂点に入る
            a, b = A[v], B[v]
            while parent[a] != a:
                a = parent[a]
            while parent[b] != b:
                b = parent[b]
            if size[a] < size[b]:
                a, b = b, a
            history[v] = (a, b, ring[a], now)
            if a == b:
                if not ring[a]:
                    ring[a] = 1
                    now += 1
            else:
                if not (ring[a] and ring[b]):
                    now += 1
                parent[b] = a
                size[a] += size[b]
                ring[a] |= ring[b]
            ans[v] = now
            stack.append(-v)
            for u in graph[v]:
                if u != above[v]:
                    above[u] = v
                    stack.append(u)
        else:  # 頂点から出る（足す前にもどす）
            a, b, r, now = history[-v]
            ring[a] = r
            if a != b:
                parent[b] = b
                size[a] -= size[b]
    print(*ans[2:])


main()
