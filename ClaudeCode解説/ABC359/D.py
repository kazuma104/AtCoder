N, K = map(int, input().split())
S = input()
MOD = 998244353
dp = {"": 1}
for s in S:
    new = {}
    for last, x in dp.items():
        for c in ("AB" if s == "?" else s):
            t = last + c
            if len(t) == K:
                if t == t[::-1]:
                    continue
                t = t[1:]
            new[t] = (new.get(t, 0) + x) % MOD
    dp = new
print(sum(dp.values()) % MOD)
