import numpy as np

MOD = 998244353


def main():
    N, K = map(int, input().split())
    S = list(map(int, input().split()))
    n = N - 1  # 0 〜 N-2 次まで
    fact = [1] * N
    for i in range(1, N):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * N
    inv[-1] = pow(fact[-1], MOD - 2, MOD)
    for i in range(N - 1, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    f = np.zeros(n, dtype=np.int64)
    for s in S:
        f[s - 1] = inv[s - 1]
    size = 2 * n
    while size % 8:
        size += 1

    def transform(a):  # 15 ビットずつに分けて FFT
        return np.fft.rfft(a >> 15, size), np.fft.rfft(a & 32767, size)

    def multiply(p, q):
        a = np.rint(np.fft.irfft(p[0] * q[0], size)[:n]).astype(np.int64) % MOD
        b = np.rint(np.fft.irfft(p[0] * q[1] + p[1] * q[0], size)[:n]).astype(np.int64) % MOD
        c = np.rint(np.fft.irfft(p[1] * q[1], size)[:n]).astype(np.int64) % MOD
        return (((a << 15) + b) % MOD * 32768 + c) % MOD

    F = transform(f)
    result = f
    for bit in bin(N)[3:]:
        T = transform(result)
        result = multiply(T, T)
        if bit == "1":
            result = multiply(transform(result), F)
    print(int(result[N - 2]) * fact[N - 2] % MOD)


main()
