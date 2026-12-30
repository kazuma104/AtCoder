import numpy as np

MOD = 998244353


def multiply(a, b):  # 15 ビットずつに分けて、誤差の出ない FFT
    n = len(a) + len(b) - 1
    size = 1 << n.bit_length()
    a1, a0 = np.fft.rfft(a >> 15, size), np.fft.rfft(a & 32767, size)
    b1, b0 = np.fft.rfft(b >> 15, size), np.fft.rfft(b & 32767, size)

    def back(x):
        return np.rint(np.fft.irfft(x, size)[:n]).astype(np.int64) % MOD

    high = back(a1 * b1)
    middle = back(a1 * b0 + a0 * b1)
    low = back(a0 * b0)
    return ((high << 15) % MOD * (1 << 15) + (middle << 15) + low) % MOD


N, A, B, C = map(int, input().split())
f = [0] * (N + 1)
for n in range(0, N + 1, A):
    f[n] = 1
for step in (B, C):
    for n in range(step, N + 1):
        f[n] = (f[n] + f[n - step]) % MOD
print(f[N])

inv = [1] * (N + 1)
fact = 1
for i in range(1, N + 1):
    fact = fact * i % MOD
inv[N] = pow(fact, -1, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
inv = np.array(inv, dtype=np.int64)


def box(step):  # step の倍数の所だけ 1/i! を残す
    a = np.zeros(N + 1, dtype=np.int64)
    a[::step] = inv[::step]
    return a


two = multiply(box(A), box(B))[:N + 1]
total = int((two * box(C)[::-1] % MOD).sum()) % MOD
print(total * fact % MOD)
