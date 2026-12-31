N = int(input())
S = input() + ".."
T = input() + ".."
dist = {S: 0}
queue = [S]
for s in queue:
    if s == T:
        break
    k = s.index(".")
    for x in range(N + 1):
        if s[x] != "." and s[x + 1] != ".":
            t = list(s)
            t[k], t[k + 1] = s[x], s[x + 1]
            t[x] = t[x + 1] = "."
            t = "".join(t)
            if t not in dist:
                dist[t] = dist[s] + 1
                queue.append(t)
print(dist.get(T, -1))
