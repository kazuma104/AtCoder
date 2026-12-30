from collections import defaultdict

N, M = map(int, input().split())
MOD = 998244353
NONE = M + 1  # まだない
dp = {(NONE, NONE, NONE): 1}
for _ in range(N):
    new = defaultdict(int)
    for (a, b, c), ways in dp.items():
        ways %= MOD
        for x in range(1, M + 1):
            if x <= a:
                new[x, b, c] += ways
            elif x <= b:
                new[a, x, c] += ways
            elif x <= c:
                new[a, b, x] += ways
    dp = new
print(sum(ways for (a, b, c), ways in dp.items() if c <= M) % MOD)
