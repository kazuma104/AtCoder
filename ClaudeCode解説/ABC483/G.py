import sys

MOD = 998244353


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    top = max(data[1::2])
    fact = [1] * (top + 1)
    for i in range(1, top + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (top + 1)  # 階乗の逆元
    inv[top] = pow(fact[top], MOD - 2, MOD)
    for i in range(top, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    out = []
    for i in range(1, len(data), 2):
        N, K = data[i], data[i + 1]
        d = N - 2 * K
        total = 0
        for m in range(1, K + 1):
            # C(K, m) C(N-K, K-m) m / (d + m) から、m によらない部分を除いたもの
            s = inv[m] * inv[K - m] % MOD * inv[K - m] % MOD
            z = d + m
            s = s * inv[z] % MOD * m % MOD  # 1 / (N-2K+m)! をここで掛ける
            total += s * (inv[z] * fact[z - 1] % MOD) % MOD
        total = total % MOD * d % MOD * fact[K] % MOD * fact[N - K] % MOD
        total = total * inv[N] % MOD * fact[K] % MOD * fact[N - K] % MOD
        out.append(total * fact[N] % MOD * fact[N] % MOD)
    print("\n".join(map(str, out)))


main()
