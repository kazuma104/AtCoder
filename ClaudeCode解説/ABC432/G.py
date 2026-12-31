import sys
import numpy as np

MOD = 998244353


def convolve(f, g):
    size = 1 << (len(f) + len(g) - 2).bit_length()
    rfft, irfft = np.fft.rfft, np.fft.irfft
    f1, f2 = rfft(f >> 15, size), rfft(f & 32767, size)
    g1, g2 = rfft(g >> 15, size), rfft(g & 32767, size)
    high = np.rint(irfft(f1 * g1, size)).astype(np.int64) % MOD
    mid = np.rint(irfft(f1 * g2 + f2 * g1, size)).astype(np.int64) % MOD
    low = np.rint(irfft(f2 * g2, size)).astype(np.int64) % MOD
    return ((high * (1 << 15) + mid) % MOD * (1 << 15) + low) % MOD


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
V = int(data[2:].max())
p = np.bincount(data[2:2 + N], minlength=V + 1)
q = np.bincount(data[2 + N:], minlength=V + 1)
fact = [1] * (V + 1)
for i in range(1, V + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (V + 1)
inv[V] = pow(fact[V], -1, MOD)
for i in range(V, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
fact = np.array(fact, dtype=np.int64)
inv = np.array(inv, dtype=np.int64)
inner = convolve(p * fact % MOD, inv[::-1])[V:2 * V + 1]
print(int((q * inv % MOD * inner % MOD).sum() % MOD))
