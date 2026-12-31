a, N = map(int, input().split())
LIMIT = 10**6
dist = [-1] * LIMIT
dist[1] = 0
queue = [1]
for x in queue:
    nexts = [x * a]
    if x >= 10 and x % 10 != 0:
        s = str(x)
        nexts.append(int(s[-1] + s[:-1]))
    for y in nexts:
        if y < LIMIT and dist[y] < 0:
            dist[y] = dist[x] + 1
            queue.append(y)
print(dist[N])
