import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    back = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 3 * Q, 3):
        t, u, v = data[i], data[i + 1], data[i + 2]
        graph[u].append(v)
        back[v].append((u, t))
    # 1. 終わった順に並べる
    order = []
    seen = [False] * (N + 1)
    for s in range(1, N + 1):
        if seen[s]:
            continue
        seen[s] = True
        stack = [s]
        while stack:
            v = stack[-1]
            if graph[v]:
                u = graph[v].pop()
                if not seen[u]:
                    seen[u] = True
                    stack.append(u)
            else:
                order.append(stack.pop())
    # 2. 逆向きにたどる
    A = [0] * (N + 1)
    group = [0] * (N + 1)
    for s in reversed(order):
        if group[s]:
            continue
        group[s] = s
        members = [s]
        value = 1
        for v in members:
            for u, t in back[v]:
                if group[u] == 0:
                    group[u] = s
                    members.append(u)
                elif group[u] != s:
                    value = max(value, A[u] + t)
        for v in members:
            A[v] = value
    for i in range(2, 2 + 3 * Q, 3):
        if data[i] == 1 and group[data[i + 1]] == group[data[i + 2]]:
            print("No")
            return
    print("Yes")
    print(*A[1:])


main()
