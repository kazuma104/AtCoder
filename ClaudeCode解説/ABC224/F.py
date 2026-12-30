S = input()
MOD = 998244353
count = 1
last = total = int(S[0])
for c in S[1:]:
    d = int(c)
    total = (2 * total + 9 * last + 2 * d * count) % MOD
    last = (10 * last + 2 * d * count) % MOD
    count = 2 * count % MOD
print(total)
