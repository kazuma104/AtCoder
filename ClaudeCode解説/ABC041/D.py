N, M = map(int, input().split())
before = [0] * N  # before[v] = v より先のはずのうさぎの集合
for _ in range(M):
    x, y = map(int, input().split())
    before[y - 1] |= 1 << (x - 1)

dp = [0] * (1 << N)
dp[0] = 1
for used in range(1 << N):
    if dp[used] == 0:
        continue
    for v in range(N):
        if used >> v & 1:
            continue  # もうゴールしている
        if before[v] & used == before[v]:
            dp[used | 1 << v] += dp[used]
print(dp[-1])
