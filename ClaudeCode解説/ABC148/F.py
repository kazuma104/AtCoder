import sys
input = sys.stdin.readline

N, u, v = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)


def distances(start):
    dist = [-1] * (N + 1)
    dist[start] = 0
    stack = [start]
    while stack:
        x = stack.pop()
        for y in graph[x]:
            if dist[y] == -1:
                dist[y] = dist[x] + 1
                stack.append(y)
    return dist


du = distances(u)
dv = distances(v)
print(max(dv[x] for x in range(1, N + 1) if du[x] < dv[x]) - 1)
