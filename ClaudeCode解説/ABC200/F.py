S = input()
K = int(input())
MOD = 10**9 + 7

if len(S) * K == 1:
    print(0)
else:
    # 割合を2倍して、整数で数える
    doubled = 0
    for a, b in zip(S, S[1:] + S[0]):
        if a == "?" or b == "?":
            doubled += 1
        elif a != b:
            doubled += 2
    quarter = pow(4, MOD - 2, MOD)
    total = pow(2, S.count("?") * K, MOD)
    print(total * K % MOD * doubled % MOD * quarter % MOD)
