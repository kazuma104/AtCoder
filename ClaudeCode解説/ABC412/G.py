import sys
import random
import numpy as np

MOD = 998244353


def solve(K, Q):  # K X = Q となる X を求める（できなければ None）
    n = len(K)
    A = np.concatenate((K, Q), axis=1) % MOD
    for i in range(n):
        rows = np.flatnonzero(A[i:, i])
        if len(rows) == 0:
            return None
        r = i + rows[0]
        if r != i:
            A[[i, r]] = A[[r, i]]
        A[i] = A[i] * pow(int(A[i, i]), -1, MOD) % MOD
        f = A[:, i].copy()
        f[i] = 0
        A = (A - f[:, None] * A[i]) % MOD
    return A[:, n:]


def characteristic(A):  # det(t I - A) の係数（次数の低い順）
    n = len(A)
    A = A.copy()
    for i in range(n - 2):  # ヘッセンベルグ形に直す
        rows = np.flatnonzero(A[i + 1:, i])
        if len(rows) == 0:
            continue
        r = i + 1 + rows[0]
        if r != i + 1:
            A[[i + 1, r]] = A[[r, i + 1]]
            A[:, [i + 1, r]] = A[:, [r, i + 1]]
        f = A[i + 2:, i] * pow(int(A[i + 1, i]), -1, MOD) % MOD
        A[i + 2:] = (A[i + 2:] - f[:, None] * A[i + 1]) % MOD
        A[:, i + 1] = (A[:, i + 1] + (A[:, i + 2:] * f % MOD).sum(axis=1)) % MOD
    p = [np.zeros(n + 1, dtype=np.int64)]
    p[0][0] = 1
    for i in range(n):
        new = np.roll(p[i], 1)
        new = (new - int(A[i, i]) * p[i]) % MOD
        t = 1
        for j in range(i - 1, -1, -1):
            t = t * int(A[j + 1, j]) % MOD
            new = (new - int(A[j, i]) * t % MOD * p[j]) % MOD
        p.append(new)
    return [int(x) for x in p[n]]


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M = data[0], data[1]
    A = data[2:2 + N]
    owner = [i for i in range(N) for _ in range(A[i])]
    n = len(owner)
    edges = set(zip(data[2 + N::2], data[3 + N::2]))
    P = np.zeros((n, n), dtype=np.int64)  # コスト 0
    Q = np.zeros((n, n), dtype=np.int64)  # コスト 1
    for i in range(n):
        for j in range(i + 1, n):
            r = random.randrange(1, MOD)
            if owner[i] == owner[j]:
                P[i, j], P[j, i] = r, MOD - r
            elif (owner[i] + 1, owner[j] + 1) in edges:
                Q[i, j], Q[j, i] = r, MOD - r
    c = random.randrange(1, MOD)
    X = solve(P + c * Q % MOD, Q)
    if X is None:
        print(-1)
        return
    # det(I + y X) = Σ (-1)^k（特性多項式の n-k 次の係数）y^k、y = x - c
    f = characteristic(X)[::-1]
    f = [(-a if k % 2 else a) % MOD for k, a in enumerate(f)]
    # y = x - c を代入して、x の多項式に直す
    result = [0]
    for a in reversed(f):
        new = [0] + result
        for i, x in enumerate(result):
            new[i] = (new[i] - c * x) % MOD
        new[0] = (new[0] + a) % MOD
        result = new
    k = 0
    while result[k] == 0:
        k += 1
    print(k // 2)


main()
