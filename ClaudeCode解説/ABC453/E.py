def main():
    MOD = 998244353
    N = int(input())
    x = [0] * (N + 2)
    z = [0] * (N + 2)
    for _ in range(N):
        l, r = map(int, input().split())
        x[l] += 1
        x[r + 1] -= 1
        s, t = max(l, N - r), min(r, N - l)
        if s <= t:
            z[s] += 1
            z[t + 1] -= 1
    for a in range(1, N + 1):
        x[a] += x[a - 1]
        z[a] += z[a - 1]
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 1)
    inv[N] = pow(fact[N], -1, MOD)
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    ans = 0
    for a in range(1, N):
        both = z[a]
        k = a - (x[a] - both)
        if x[a] + x[N - a] - both == N and 0 <= k <= both:
            ans += fact[both] * inv[k] % MOD * inv[both - k]
    print(ans % MOD)


main()
