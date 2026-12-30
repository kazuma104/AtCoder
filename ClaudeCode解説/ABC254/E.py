import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)
for _ in range(int(input())):
    x, k = map(int, input().split())
    seen = {x}
    now = [x]
    for _ in range(k):
        following = []
        for v in now:
            for to in graph[v]:
                if to not in seen:
                    seen.add(to)
                    following.append(to)
        now = following
    print(sum(seen))
