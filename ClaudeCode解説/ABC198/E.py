import sys
input = sys.stdin.readline

N = int(input())
C = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

count = [0] * (10**5 + 1)
good = []
parent = [0] * (N + 1)
stack = [1]
while stack:
    v = stack.pop()
    if v < 0:  # 頂点から出る
        count[C[~v]] -= 1
        continue
    if count[C[v]] == 0:
        good.append(v)
    count[C[v]] += 1
    stack.append(~v)
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            stack.append(to)
print("\n".join(map(str, sorted(good))))
