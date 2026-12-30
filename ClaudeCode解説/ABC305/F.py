N, M = map(int, input().split())
visited = [False] * (N + 1)
visited[1] = True
path = [1]  # 来た道
while True:
    answer = input().split()
    if answer[0] in ("OK", "-1"):
        break
    near = list(map(int, answer[1:]))
    new = [v for v in near if not visited[v]]
    if new:
        v = new[-1]
        visited[v] = True
        path.append(v)
    else:
        path.pop()
        v = path[-1]
    print(v, flush=True)
