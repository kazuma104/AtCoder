def main():
    N = int(input())
    MOD = 998244353
    half = (MOD + 1) // 2
    f = [1]
    power = 1  # 1 / 2^(n-1)
    for n in range(2, N + 1):
        power = power * half % MOD
        c = 0  # x = 0 としたときの f[n][n]
        for g in f:
            c = (c + g) * half % MOD
        x = c * pow(2 - power, MOD - 2, MOD) % MOD
        new = [x]
        for g in f:
            x = (x + g) * half % MOD
            new.append(x)
        f = new
    print(*f)


main()
