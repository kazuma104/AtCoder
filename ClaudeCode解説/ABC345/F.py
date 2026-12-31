import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    if K % 2 == 1:
        print("No")
        return
    graph = [[] for _ in range(N + 1)]
    for e in range(1, M + 1):
        u, v = data[2 * e + 1], data[2 * e + 2]
        graph[u].append((v, e))
        graph[v].append((u, e))
    parent = [0] * (N + 1)
    edge = [0] * (N + 1)  # 親との辺の番号（根は 0）
    seen = [False] * (N + 1)
    order = []
    for s in range(1, N + 1):
        if seen[s]:
            continue
        seen[s] = True
        stack = [s]
        while stack:
            v = stack.pop()
            order.append(v)
            for u, e in graph[v]:
                if not seen[u]:
                    seen[u] = True
                    parent[u] = v
                    edge[u] = e
                    stack.append(u)
    on = [False] * (N + 1)
    count = 0
    ans = []
    for v in reversed(order):  # 葉の方から
        if count == K:
            break
        if edge[v] and not on[v]:
            p = parent[v]
            on[v] = True
            if not on[p]:
                count += 2
            on[p] = not on[p]
            ans.append(edge[v])
    if count == K:
        print("Yes")
        print(len(ans))
        print(*ans)
    else:
        print("No")


main()
