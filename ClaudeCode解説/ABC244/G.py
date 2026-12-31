import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
S = [0] + list(map(int, input().strip()))

path = [1]
S[1] ^= 1  # S[v] = 1 なら、まだ偶奇が間違っている
seen = [False] * (N + 1)
seen[1] = True
parent = [0] * (N + 1)
v = 1
while True:
    while graph[v] and seen[graph[v][-1]]:
        graph[v].pop()
    if graph[v]:  # 子へ進む
        to = graph[v].pop()
        seen[to] = True
        parent[to] = v
        path.append(to)
        S[to] ^= 1
        v = to
    elif v == 1:
        break
    else:  # 親へもどる
        p = parent[v]
        path.append(p)
        S[p] ^= 1
        if S[v]:  # v を直すために、もう一度往復する
            path += [v, p]
            S[v] ^= 1
            S[p] ^= 1
        v = p
if S[1]:
    c = path[-2] if len(path) > 1 else 0
    path += [c, 1, c]
print(len(path))
print(*path)
