N = int(input())
A = list(map(int, input().split()))
MOD = 998244353
FULL = (1 << 11) - 1
dp = {1: 1}  # 作れる和の集合 → 確率（最初は 0 だけ作れる）
for a in A:
    p = pow(a, MOD - 2, MOD)
    new = {}
    for s, q in dp.items():
        q = q * p % MOD
        for x in range(1, min(a, 10) + 1):
            t = (s | s << x) & FULL
            new[t] = new.get(t, 0) + q
        if a > 10:
            new[s] = new.get(s, 0) + q * (a - 10)
    dp = {s: q % MOD for s, q in new.items()}
print(sum(q for s, q in dp.items() if s >> 10 & 1) % MOD)
