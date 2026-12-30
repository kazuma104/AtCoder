import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    graph = [[] for _ in range(N + 1)]
    pos = 3
    for _ in range(M):
        a, b, c = data[pos:pos + 3]
        pos += 3
        graph[a].append((b, c))
        graph[b].append((a, -c))
    group = [0] * (N + 1)
    height = [0] * (N + 1)
    infinite = [False] * (N + 1)
    for s in range(1, N + 1):
        if group[s]:
            continue
        group[s] = s
        stack = [s]
        while stack:
            v = stack.pop()
            for u, c in graph[v]:
                if group[u] == 0:
                    group[u] = s
                    height[u] = height[v] + c
                    stack.append(u)
                elif height[u] != height[v] + c:
                    infinite[s] = True
    out = []
    for _ in range(Q):
        x, y = data[pos], data[pos + 1]
        pos += 2
        if group[x] != group[y]:
            out.append("nan")
        elif infinite[group[x]]:
            out.append("inf")
        else:
            out.append(str(height[y] - height[x]))
    print("\n".join(out))


main()
