N = int(input())
graph = [[] for _ in range(N + 1)]
rest = set()  # 加えられる辺
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
color = [-1] * (N + 1)
color[1] = 0
queue = [1]
for v in queue:
    for u in graph[v]:
        if color[u] < 0:
            color[u] = 1 - color[v]
            queue.append(u)
for i in range(1, N + 1):
    for j in range(i + 1, N + 1):
        if color[i] != color[j] and j not in graph[i]:
            rest.add((i, j))
my_turn = len(rest) % 2 == 1
print("First" if my_turn else "Second", flush=True)
while True:
    if my_turn:
        i, j = rest.pop()
        print(i, j, flush=True)
    else:
        i, j = map(int, input().split())
        if i < 0:
            break
        rest.discard((i, j))
    my_turn = not my_turn
