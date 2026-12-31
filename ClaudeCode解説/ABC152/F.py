N = int(input())
graph = [[] for _ in range(N + 1)]
for i in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append((b, 1 << i))
    graph[b].append((a, 1 << i))

path = [0] * (N + 1)  # 根からの道の辺（ビット）
stack = [(1, 0)]
while stack:
    v, parent = stack.pop()
    for u, edge in graph[v]:
        if u != parent:
            path[u] = path[v] | edge
            stack.append((u, v))

# (選んだ道の辺, 符号) を、条件を1つずつ増やしながら作る
states = [(0, 1)]
for _ in range(int(input())):
    u, v = map(int, input().split())
    p = path[u] ^ path[v]
    states += [(edges | p, -sign) for edges, sign in states]

print(sum(sign << (N - 1 - bin(edges).count("1")) for edges, sign in states))
