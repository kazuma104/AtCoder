S = input()
MOD = 10**9 + 7

n, a, ab, abc = 1, 0, 0, 0
for c in S:
    if c == "A":
        a = (a + n) % MOD
    elif c == "B":
        ab = (ab + a) % MOD
    elif c == "C":
        abc = (abc + ab) % MOD
    else:
        abc = (3 * abc + ab) % MOD
        ab = (3 * ab + a) % MOD
        a = (3 * a + n) % MOD
        n = 3 * n % MOD
print(abc)
