import numpy as np

MOD = 998244353
N, M = map(int, input().split())
bad = [input() for _ in range(M)]
states = [""]
for s in states:
    if len(s) < 5:
        states += [s + "a", s + "b"]
index = {s: i for i, s in enumerate(states)}
size = len(states)
A = np.zeros((size, size), dtype=np.int64)
for s in states:
    for c in "ab":
        t = s + c
        if not any(t.endswith(b) for b in bad):
            A[index[s], index[t[-5:]]] += 1


def multiply(X, Y):  # あふれないように、X を 15 ビットずつに分ける
    high = (X >> 15) @ Y % MOD
    return (high * 32768 + (X & 32767) @ Y) % MOD


v = np.zeros((1, size), dtype=np.int64)
v[0, 0] = 1
while N > 0:
    if N & 1:
        v = multiply(v, A)
    A = multiply(A, A)
    N >>= 1
print(int(v.sum() % MOD))
