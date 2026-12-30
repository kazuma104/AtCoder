import sys
input = sys.stdin.readline

N = int(input())
C = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

parent = [0] * (N + 1)
order = [1]
for v in order:
    for u in graph[v]:
        if u != parent[v]:
            parent[u] = v
            order.append(u)
size = [1] * (N + 1)
for v in reversed(order):
    size[parent[v]] += size[v]

# かたまりの大きさ。1〜N は「頂点 u の下」、N+c は「色 c の、根のかたまり」
rest = size[:N + 1] + [N] * N
now = [N + c for c in range(N + 1)]  # 色ごとの、今いるかたまり

stack = [(1, -1)]  # (頂点, 戻す値)。戻す値が 0 以上なら、戻るとき
while stack:
    v, old = stack.pop()
    c = C[parent[v]]  # 親の色
    if old >= 0:
        now[c] = old  # 元に戻す
        continue
    if v != 1:
        stack.append((v, now[c]))
        now[c] = v
    rest[now[C[v]]] -= size[v]
    for u in graph[v]:
        if u != parent[v]:
            stack.append((u, -1))

ans = [N * (N + 1) // 2] * (N + 1)
for v in range(2, N + 1):
    s = rest[v]
    ans[C[parent[v]]] -= s * (s + 1) // 2
for c in range(1, N + 1):
    s = rest[N + c]
    ans[c] -= s * (s + 1) // 2
print("\n".join(map(str, ans[1:])))
