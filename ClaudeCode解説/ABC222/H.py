def main():
    N = int(input())
    MOD = 998244353
    m = 2 * N
    before, now = 0, 1  # d_{k-1}, d_k
    fact = 1
    for k in range(N - 1):
        before, now = now, (3 * (m - k) * now + (2 * m - k + 1) * k % MOD * before) % MOD
        fact = fact * (k + 1) % MOD
    # d_{N-1} ÷ (N-1)! ÷ N
    print(now * pow(fact * N, MOD - 2, MOD) % MOD)


main()
