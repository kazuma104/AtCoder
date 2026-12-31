import numpy as np
from collections import Counter

N = int(input())
kinds = Counter(input().split())
same = Counter(kinds.values())  # 個数 → その個数の色が何種類あるか
MOD = 998244353

fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], MOD - 2, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
F = np.array(fact, dtype=np.int64)
I = np.array(inv, dtype=np.int64)

ans = np.full(N + 1, len(kinds), dtype=np.int64)
for c, number in same.items():
    # K = 0 〜 N-c のとき、選ばれないことがある
    miss = F[N:c - 1:-1] if c > 0 else F[::-1]  # (N-K)!
    miss = miss * I[N - c::-1] % MOD  # ÷ (N-c-K)!
    miss = miss * (fact[N - c] * inv[N] % MOD * number % MOD) % MOD
    ans[:N - c + 1] -= miss
print("\n".join(map(str, (ans[1:] % MOD).tolist())))
