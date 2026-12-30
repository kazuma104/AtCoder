import sys
input = sys.stdin.readline

N = int(input())
after = [[] for _ in range(N + 1)]
seen = [False] * (N + 1)
queue = []
for i in range(1, N + 1):
    a, b = map(int, input().split())
    if a == 0:
        seen[i] = True
        queue.append(i)
    else:
        after[a].append(i)
        after[b].append(i)
for v in queue:
    for u in after[v]:
        if not seen[u]:
            seen[u] = True
            queue.append(u)
print(len(queue))
