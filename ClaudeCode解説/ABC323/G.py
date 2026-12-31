import numpy as np

MOD = 998244353


def characteristic(M):  # det(xI - M) の係数（低い次数から）
    M = M.copy() % MOD
    n = len(M)
    for k in range(n - 2):  # ヘッセンベルグ形にする
        rows = np.flatnonzero(M[k + 1:, k])
        if len(rows) == 0:
            continue
        r = int(rows[0]) + k + 1
        if r != k + 1:
            M[[k + 1, r]] = M[[r, k + 1]]
            M[:, [k + 1, r]] = M[:, [r, k + 1]]
        inv = pow(int(M[k + 1, k]), MOD - 2, MOD)
        f = M[k + 2:, k] * inv % MOD
        M[k + 2:, k:] = (M[k + 2:, k:] - f[:, None] * M[k + 1, k:]) % MOD
        M[:, k + 1] = (M[:, k + 1] + (M[:, k + 2:] * f % MOD).sum(axis=1)) % MOD
    # p[i] = 左上の i × i の固有多項式
    p = np.zeros((n + 1, n + 1), dtype=np.int64)
    p[0, 0] = 1
    for i in range(n):
        p[i + 1, 1:] = p[i, :-1]
        p[i + 1] = (p[i + 1] - int(M[i, i]) * p[i]) % MOD
        c = 1
        factors = np.zeros(i, dtype=np.int64)
        for j in range(i - 1, -1, -1):
            c = c * int(M[j + 1, j]) % MOD
            factors[j] = c
        factors = factors * M[:i, i] % MOD
        if i:
            total = np.zeros(n + 1, dtype=np.int64)
            for s in range(0, i, 8):  # あふれないように 8 個ずつ足す
                total += (factors[s:s + 8, None] * p[s:min(s + 8, i)]).sum(axis=0) % MOD
            p[i + 1] = (p[i + 1] - total) % MOD
    return p[n]


N = int(input())
P = np.array(input().split(), dtype=np.int64)
i = np.arange(N)
edge = ((i[:, None] < i) & (P[:, None] > P)) | ((i[:, None] > i) & (P[:, None] < P))
A = -edge.astype(np.int64)
A[i, i] = edge.sum(axis=1)
A = A[1:, 1:]
M = (A + A.sum(axis=0)) % MOD * pow(N, MOD - 2, MOD) % MOD
n = N - 1
c = characteristic(M).tolist()
# det(I + zM) の z^k の係数 = (-1)^k × c[n - k]
q = [(-1) ** k * c[n - k] % MOD for k in range(n + 1)]
answer = [0] * (n + 1)
for x in reversed(q):  # z = x - 1 を代入する（ホーナー法）
    answer = [((answer[k - 1] if k else 0) - answer[k]) % MOD for k in range(n + 1)]
    answer[0] = (answer[0] + x) % MOD
scale = pow(N, N - 2, MOD)
print(*[a * scale % MOD for a in answer])
