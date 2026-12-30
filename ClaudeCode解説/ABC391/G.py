N, M = map(int, input().split())
S = input()
MOD = 998244353


def step(state, c):  # 行 state に、文字 c を加えた後の行
    old = [0]
    for j in range(N):
        old.append(old[-1] + (state >> j & 1))
    new = [0]
    for j in range(N):
        if S[j] == c:
            new.append(old[j] + 1)
        else:
            new.append(max(new[j], old[j + 1]))
    return sum((new[j + 1] - new[j]) << j for j in range(N))


letters = sorted(set(S))
table = [[step(s, c) for c in letters] for s in range(1 << N)]
dp = [0] * (1 << N)
dp[0] = 1
for _ in range(M):
    new = [x * (26 - len(letters)) for x in dp]  # S にない文字
    for s, x in enumerate(dp):
        if x:
            for t in table[s]:
                new[t] += x
    dp = [x % MOD for x in new]
ans = [0] * (N + 1)
for s, x in enumerate(dp):
    ans[bin(s).count("1")] += x
print(*[x % MOD for x in ans])
