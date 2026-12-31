def main():
    MOD = 998244353
    N = int(input())
    S = input()
    lengths = {}
    for part in S.split("x"):
        if part:
            lengths[len(part)] = lengths.get(len(part), 0) + 1
    fact = [1] * (N + 2)
    for i in range(1, N + 2):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 2)
    inv[N + 1] = pow(fact[N + 1], -1, MOD)
    for i in range(N + 1, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    power = [1] * (N + 2)
    for i in range(1, N + 2):
        power[i] = power[i - 1] * 2 % MOD

    def u(n, m):  # 1 / (1 - 2x + x^m) の x^n の係数
        total = 0
        j = 0
        sign = 1
        while n - m * j >= 0:
            a = n - (m - 1) * j
            total += sign * (
                fact[a] * inv[j] % 998244353 * inv[a - j] % 998244353 * power[a - j] % 998244353
            )
            sign = -sign
            j += 1
        return total

    longs = sorted(lengths, reverse=True)
    small = 1  # k 以下のかたまりの分
    before = 1
    for k in range(1, N + 1):
        while longs and longs[-1] <= k:
            L = longs.pop()
            small = small * pow(power[L], lengths[L], MOD) % MOD
        now = small
        for L in longs:
            g = (u(L + 1, k + 2) - u(L, k + 2)) % MOD
            now = now * pow(g, lengths[L], MOD) % MOD
        print((now - before) % MOD)
        before = now


main()
