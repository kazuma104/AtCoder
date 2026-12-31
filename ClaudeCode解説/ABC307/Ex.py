import numpy as np

L, W = map(int, input().split())
S = input()
P = input()
letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
number = {c: i + 1 for i, c in enumerate(letters)}
number["."] = number["_"] = 0
n = L + W - 1
def fast_size(n):  # n 以上で、2, 3, 5 だけの積になる数（FFT が速い）
    while True:
        m = n
        for p in (2, 3, 5):
            while m % p == 0:
                m //= p
        if m == 1:
            return n
        n += 1


size = fast_size(n + W)
T = np.zeros(size)
T[:L] = T[n:n + L] = [number[c] for c in S]  # 輪を 1 周と少し
T[n + W:] = 0
weight = np.zeros(size)
weight[:W] = [c != "_" for c in P]
Q = np.zeros(size)
Q[:W] = [number[c] for c in P]


def slide(a, b):  # c[k] = Σ a[i] * b[i + k]
    return np.fft.irfft(np.conj(np.fft.rfft(a)) * np.fft.rfft(b), size)[:n]


D = (Q * Q).sum() - 2 * slide(Q, T) + slide(weight, T * T)
print(int((np.rint(D) == 0).sum()))
