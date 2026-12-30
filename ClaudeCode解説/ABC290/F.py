import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    MOD = 998244353
    size = 2 * max(data[1:]) + 1
    fact = [1] * size
    for i in range(1, size):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * size
    inv[-1] = pow(fact[-1], MOD - 2, MOD)
    for i in range(size - 1, 0, -1):
        inv[i - 1] = inv[i] * i % MOD

    def comb(n, r):
        if r < 0 or r > n:
            return 0
        return fact[n] * inv[r] % MOD * inv[n - r] % MOD

    out = [(comb(2 * n - 3, n - 2) + n * comb(2 * n - 4, n - 3)) % MOD for n in data[1:]]
    print("\n".join(map(str, out)))


main()
