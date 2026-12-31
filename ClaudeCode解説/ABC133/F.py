import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b, c, d = map(int, input().split())
    graph[a].append((b, c, d))
    graph[b].append((a, c, d))

# 親と深さを求める
parent = [0] * (N + 1)
depth = [0] * (N + 1)
stack = [1]
while stack:
    v = stack.pop()
    for u, c, d in graph[v]:
        if u != parent[v]:
            parent[u] = v
            depth[u] = depth[v] + 1
            stack.append(u)

up = [parent]  # up[k][v] = v から 2^k 個上の祖先
for _ in range(16):
    p = up[-1]
    up.append([p[x] for x in p])


def lca(u, v):
    if depth[u] < depth[v]:
        u, v = v, u
    diff = depth[u] - depth[v]
    k = 0
    while diff:
        if diff & 1:
            u = up[k][u]
        diff >>= 1
        k += 1
    if u == v:
        return u
    for p in reversed(up):
        if p[u] != p[v]:
            u, v = p[u], p[v]
    return parent[u]


asks = [[] for _ in range(N + 1)]  # 頂点ごとの質問
for i in range(Q):
    x, y, u, v = map(int, input().split())
    asks[u].append((i, x, y, 1))
    asks[v].append((i, x, y, 1))
    asks[lca(u, v)].append((i, x, y, -2))

ans = [0] * Q
count = [0] * N  # 今の頂点までの、色ごとの本数
length = [0] * N  # 今の頂点までの、色ごとの長さの合計
dist = 0
stack = [(1, 0, 0, True)]  # (頂点, 辺の色, 辺の長さ, 入るときか)
while stack:
    v, c, d, entering = stack.pop()
    if not entering:  # 戻るときは、元に戻す
        dist -= d
        count[c] -= 1
        length[c] -= d
        continue
    dist += d
    count[c] += 1
    length[c] += d
    stack.append((v, c, d, False))
    for i, x, y, sign in asks[v]:
        ans[i] += sign * (dist - length[x] + y * count[x])
    for u, color, w in graph[v]:
        if u != parent[v]:
            stack.append((u, color, w, True))
print("\n".join(map(str, ans)))
