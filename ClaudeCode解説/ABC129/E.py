L = input()
MOD = 10**9 + 7

same, less = 1, 0
for c in L:
    if c == "1":
        less = (3 * less + same) % MOD
        same = 2 * same % MOD
    else:
        less = 3 * less % MOD
print((same + less) % MOD)
