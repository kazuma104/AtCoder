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


N, P = map(int, input().split())
p = P * pow(100, -1, MOD) % MOD
q = (1 - p) % MOD
fact = [1] * (N + 1)
inv_fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv_fact[N] = pow(fact[N], -1, MOD)
for i in range(N, 0, -1):
    inv_fact[i - 1] = inv_fact[i] * i % MOD
G = [1] * (N + 1)
for n in range(N - 1, 0, -1):
    inverse = inv_fact[n] * fact[n - 1] % MOD  # 1 / n
    G[n] = G[n + 1] * (1 + q * inverse) % MOD
A = np.array([fact[t - 2] * G[t] % MOD for t in range(2, N + 1)], dtype=np.int64)
B = []
power = 1
for j in range(N - 1):
    B.append(power * inv_fact[j] % MOD)
    power = power * q % MOD
B = np.array(B[::-1], dtype=np.int64)
S = multiply(A, B)[N - 2:].tolist()  # S[k - 2] が、k についての合計
ans = [G[1]]
power = p
for k in range(2, N + 1):
    ans.append(S[k - 2] * power % MOD * inv_fact[k - 2] % MOD)
    power = power * p % MOD
print("\n".join(map(str, ans)))
