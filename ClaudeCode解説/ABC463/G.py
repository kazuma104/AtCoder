import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    T = data[0]
    S = 200005
    fact = [1] * S
    for i in range(1, S):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * S
    inv[-1] = pow(fact[-1], -1, MOD)
    for i in range(S - 1, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    half = (MOD + 1) // 2
    down = [1] * S  # 1 / 2^n
    for i in range(1, S):
        down[i] = down[i - 1] * half % MOD
    B = 500
    ans = [0] * T
    order = []
    for q in range(T):
        N, X = data[1 + 2 * q], data[2 + 2 * q]
        if abs(X) >= N:
            ans[q] = abs(X)
            continue
        n, m = N - 1, (N + X + 1) // 2 - 2
        # 帯、n（帯ごとに逆の向き）、番号の順
        k = (m + 1) // B
        order.append((k << 18 | (n if k % 2 == 0 else 200005 - n)) << 18 | q)
    order.sort()
    n, m, p = 0, -1, 0  # p = P(n, m)
    for x in order:
        q = x & 262143
        N, X = data[1 + 2 * q], data[2 + 2 * q]
        nn, mm = N - 1, (N + X + 1) // 2 - 2
        while n < nn:
            if 0 <= m <= n:
                p = (2 * p - fact[n] * inv[m] % 998244353 * inv[n - m]) % 998244353
            else:
                p = 2 * p % 998244353
            n += 1
        while n > nn:
            n -= 1
            if 0 <= m <= n:
                p = (p + fact[n] * inv[m] % 998244353 * inv[n - m]) % 998244353
            p = (p >> 1) if p & 1 == 0 else (p + 998244353) >> 1
        while m < mm:
            m += 1
            if m <= n:
                p = (p + fact[n] * inv[m] % 998244353 * inv[n - m]) % 998244353
        while m > mm:
            if m <= n:
                p = (p - fact[n] * inv[m] % 998244353 * inv[n - m]) % 998244353
            m -= 1
        # P(N, m+1) = 2 P(N-1, m) + C(N-1, m+1)
        whole = 2 * p + fact[n] * inv[m + 1] % MOD * inv[n - m - 1]
        total = ((N + X) * (whole % MOD) - 2 * N * p) % MOD
        ans[q] = (2 * total * down[N] - X) % MOD
    print("\n".join(map(str, ans)))


main()
