import sys
input = sys.stdin.readline

N = int(input())
graph = {}
for _ in range(N):
    a, b = map(int, input().split())
    graph.setdefault(a, []).append(b)
    graph.setdefault(b, []).append(a)
seen = {1}
queue = [1]
for v in queue:
    for u in graph.get(v, []):
        if u not in seen:
            seen.add(u)
            queue.append(u)
print(max(seen))
