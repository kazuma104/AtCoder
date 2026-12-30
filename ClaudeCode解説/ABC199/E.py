N, M = map(int, input().split())
rules = [[] for _ in range(N + 1)]
for _ in range(M):
    x, y, z = map(int, input().split())
    rules[x].append(((1 << y) - 1, z))  # Y 以下の数の集合

dp = [0] * (1 << N)
dp[0] = 1
for s in range(1, 1 << N):
    for small, z in rules[bin(s).count("1")]:
        if bin(s & small).count("1") > z:
            break
    else:
        ways = 0
        rest = s
        while rest:
            low = rest & -rest
            ways += dp[s ^ low]
            rest ^= low
        dp[s] = ways
print(dp[-1])
