import sys
import numpy as np

MOD = 998244353


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N = int(data[0])
    c = np.bincount(data[1:N + 1], minlength=N + 1).tolist()
    g = np.bincount(data[N + 1:], minlength=N + 1).tolist()
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 1)
    inv[N] = pow(fact[N], -1, MOD)
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    # 次数が 2^h 以下の多項式を、groups[h] に集める
    groups = [[] for _ in range(20)]
    for x, y in zip(c, g):
        m = min(x, y)
        if m == 0:
            continue
        s = fact[x] * fact[y] % MOD
        poly = [s * inv[x - j] % MOD * inv[y - j] % MOD * inv[j] % MOD for j in range(m + 1)]
        # C(x, j) C(y, j) j! = x! y! / ((x-j)! (y-j)! j!)
        groups[(m - 1).bit_length()].append(poly)
    now = np.ones((1, 1), dtype=np.int64)
    now = np.pad(now, ((0, 0), (0, 1)))
    h = 0
    while True:
        size = (1 << h) + 1
        extra = np.zeros((len(groups[h]), size), dtype=np.int64)
        for i, poly in enumerate(groups[h]):
            extra[i, :len(poly)] = poly
        now = np.concatenate((now, extra))
        if len(now) == 1 and not any(groups[h + 1:]):
            break
        if len(now) % 2:
            one = np.zeros((1, size), dtype=np.int64)
            one[0, 0] = 1
            now = np.concatenate((now, one))
        # 2 つずつ掛ける（15 ビットずつに分けて FFT）
        a, b = now[::2], now[1::2]
        z = 4 << h
        a1, a2 = np.fft.rfft(a >> 15, z), np.fft.rfft(a & 32767, z)
        b1, b2 = np.fft.rfft(b >> 15, z), np.fft.rfft(b & 32767, z)
        high = np.rint(np.fft.irfft(a1 * b1, z)).astype(np.int64) % MOD
        mid = np.rint(np.fft.irfft(a1 * b2 + a2 * b1, z)).astype(np.int64) % MOD
        low = np.rint(np.fft.irfft(a2 * b2, z)).astype(np.int64)
        now = ((((high << 15) + mid) % MOD << 15) + low) % MOD
        h += 1
        now = now[:, :(1 << h) + 1]
    ans = 0
    for j, r in enumerate(now[0].tolist()):
        if r:
            ans += (-1) ** j * r * fact[N - j]
    print(ans * inv[N] % MOD)


main()
