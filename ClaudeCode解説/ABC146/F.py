N, M = map(int, input().split())
S = input()

# safe[i] = i 以上で最初の、止まれるマス
safe = list(range(N + 1))
for i in range(N - 1, -1, -1):
    if S[i] == "1":
        safe[i] = safe[i + 1]

route = []
now = N
while now > 0:
    before = safe[max(0, now - M)]
    if before == now:  # 戻れるマスがない
        route = None
        break
    route.append(now - before)
    now = before
if route is None:
    print(-1)
else:
    print(*reversed(route))
