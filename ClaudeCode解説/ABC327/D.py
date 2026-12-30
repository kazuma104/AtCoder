def main():
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    graph = [[] for _ in range(N + 1)]
    for a, b in zip(A, B):
        graph[a].append(b)
        graph[b].append(a)
    color = [-1] * (N + 1)
    for s in range(1, N + 1):
        if color[s] >= 0:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            v = stack.pop()
            for u in graph[v]:
                if color[u] < 0:
                    color[u] = 1 - color[v]
                    stack.append(u)
                elif color[u] == color[v]:
                    print("No")
                    return
    print("Yes")


main()
