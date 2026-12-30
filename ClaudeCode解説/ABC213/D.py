import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

path = []
seen = [False] * (N + 1)
stack = [1]
while stack:
    v = stack.pop()
    path.append(v)
    if seen[v]:  # 戻ってきただけ
        continue
    seen[v] = True
    # 大きい順に積むと、小さい順に取り出される
    for to in sorted(graph[v], reverse=True):
        if not seen[to]:
            stack.append(v)  # to から戻ってくる場所
            stack.append(to)
print(*path)
