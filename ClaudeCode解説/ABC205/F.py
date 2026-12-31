H, W, N = map(int, input().split())
S, T = 0, 1
ROW, COL = 2, 2 + H
IN, OUT = 2 + H + W, 2 + H + W + N
graph = [set() for _ in range(OUT + N)]  # 1 流せる行き先

for r in range(H):
    graph[S].add(ROW + r)
for c in range(W):
    graph[COL + c].add(T)
for i in range(N):
    a, b, c, d = map(int, input().split())
    graph[IN + i].add(OUT + i)
    for r in range(a - 1, c):
        graph[ROW + r].add(IN + i)
    for x in range(b - 1, d):
        graph[OUT + i].add(COL + x)

flow = 0
while True:
    # 入口から出口への道を1本探す
    before = {S: -1}
    queue = [S]
    for v in queue:
        for to in graph[v]:
            if to not in before:
                before[to] = v
                queue.append(to)
    if T not in before:
        break
    v = T
    while v != S:  # 通った辺を逆向きにする
        p = before[v]
        graph[p].remove(v)
        graph[v].add(p)
        v = p
    flow += 1
print(flow)
