import numpy as np

MOD = 998244353


def matmul(A, B):  # 行列の掛け算（15 ビットずつに分ける）
    high = (A >> 15) @ B % MOD
    low = (A & 32767) @ B % MOD
    return ((high << 15) + low) % MOD


def circulant(a):  # y^M = 1 での「a を掛ける」を行列にする
    M = len(a)
    i = np.arange(M)
    return a[(i[:, None] - i[None, :]) % M]


def hadamard(a):
    n = len(a)
    k = 1
    while k < n:
        b = a.reshape(-1, 2, k)
        x = b[:, 0] + b[:, 1]
        y = b[:, 0] - b[:, 1]
        b[:, 0] = x % MOD
        b[:, 1] = y % MOD
        k *= 2
    return a


def power(a, n):  # y^M = 1 での n 乗
    M = len(a)
    result = np.zeros(M, dtype=np.int64)
    result[0] = 1
    while n:
        if n & 1:
            result = matmul(circulant(a), result)
        a = matmul(circulant(a), a)
        n >>= 1
    return result


def main():
    N, M, K = map(int, input().split())
    A = np.array(input().split(), dtype=np.int64)
    size = 1 << 20
    one = np.zeros(M, dtype=np.int64)
    one[0] = 1
    plus, minus = one.copy(), one.copy()
    plus[1 % M] += 1
    minus[1 % M] -= 1
    minus %= MOD
    # table[i] = (1+y)^i (1-y)^(L-i)
    L = min(N, 500)
    table = one[None, :]
    for _ in range(L):
        shifted = np.roll(table, 1, axis=1)
        last = table[-1:] + shifted[-1:]
        table = np.concatenate([(table - shifted) % MOD, last % MOD])
    f = np.zeros(N + 1, dtype=np.int64)
    # 区間の始まり s = 0, L, 2L, … と、最後に N - L
    starts = list(range(0, N - L + 1, L))
    count = len(starts)
    step_plus, step_minus = circulant(power(plus, L)), circulant(power(minus, L))
    P = [one]
    for _ in range(count - 1):
        P.append(matmul(step_plus, P[-1]))
    R = [power(minus, N - L - starts[-1])]
    for _ in range(count - 1):
        R.append(matmul(step_minus, R[-1]))
    R.reverse()
    if starts[-1] != N - L:
        starts.append(N - L)
        P.append(power(plus, N - L))
        R.append(one)
    left = np.array([matmul(circulant(p), r) for p, r in zip(P, R)])
    back = left[:, -np.arange(M) % M]  # 掛けて y^0 になる相手
    values = matmul(table, back.T)
    for j, s in enumerate(starts):
        f[s:s + L + 1] = values[:, j]
    # アダマール変換
    count = np.bincount(A, minlength=size).astype(np.int64)
    k = 1
    while k < size:
        b = count.reshape(-1, 2, k)
        x = b[:, 0] + b[:, 1]
        b[:, 1] = b[:, 0] - b[:, 1]
        b[:, 0] = x
        k *= 2
    g = hadamard(f[(N + count) // 2])
    x = np.arange(size, dtype=np.int64)
    score = np.ones(size, dtype=np.int64)
    while K:
        if K & 1:
            score = score * x % MOD
        x = x * x % MOD
        K >>= 1
    total = int((g * score % MOD).sum()) % MOD
    print(total * pow(size, -1, MOD) % MOD)


main()
