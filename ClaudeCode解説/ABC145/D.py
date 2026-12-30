X, Y = map(int, input().split())
MOD = 10**9 + 7
n = (X + Y) // 3
b = X - n
a = Y - n

if (X + Y) % 3 != 0 or a < 0 or b < 0:
    print(0)
else:
    top = bottom = 1
    for i in range(b):  # C(n, b)
        top = top * (n - i) % MOD
        bottom = bottom * (i + 1) % MOD
    print(top * pow(bottom, MOD - 2, MOD) % MOD)
