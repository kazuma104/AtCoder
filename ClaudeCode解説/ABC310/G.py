import numpy as np

MOD = 998244353
N, K = map(int, input().split())
A = np.array(input().split(), dtype=np.int64) - 1
B = np.array(input().split(), dtype=np.int64)


def give(to, x):  # x[i] を to[i] に渡す（合計は 2^53 より小さいので正確）
    return np.rint(np.bincount(to, weights=x, minlength=N)).astype(np.int64) % MOD


first = give(A, B)
total = np.zeros(N, dtype=np.int64)
to = np.arange(N)  # m 回渡したときの行き先
for bit in bin(K)[2:]:
    total = (total + give(to, total)) % MOD
    to = to[to]
    if bit == "1":
        total = (give(A, total) + first) % MOD
        to = A[to]
print(*(total * pow(K % MOD, MOD - 2, MOD) % MOD).tolist())
