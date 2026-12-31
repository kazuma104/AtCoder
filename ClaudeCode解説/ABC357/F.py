import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    MOD = 998244353
    size, LOG = 1, 0
    while size < N:
        size *= 2
        LOG += 1
    A = [0] * (2 * size)
    B = [0] * (2 * size)
    AB = [0] * (2 * size)
    X = [0] * (2 * size)
    Y = [0] * (2 * size)
    length = [1] * (2 * size)
    for i in range(N):
        a, b = data[2 + i], data[2 + N + i]
        A[size + i] = a
        B[size + i] = b
        AB[size + i] = a * b % MOD
    for v in range(size - 1, 0, -1):
        length[v] = 2 * length[2 * v]
        A[v] = A[2 * v] + A[2 * v + 1]
        B[v] = B[2 * v] + B[2 * v + 1]
        AB[v] = (AB[2 * v] + AB[2 * v + 1]) % MOD

    def apply(v, x, y):
        n = length[v]
        AB[v] = (AB[v] + x * (B[v] % MOD) + y * ((A[v] + x * n) % MOD)) % MOD
        A[v] = (A[v] + x * n) % MOD
        B[v] = (B[v] + y * n) % MOD
        X[v] = (X[v] + x) % MOD
        Y[v] = (Y[v] + y) % MOD

    def push(v):
        if X[v] or Y[v]:
            apply(2 * v, X[v], Y[v])
            apply(2 * v + 1, X[v], Y[v])
            X[v] = Y[v] = 0

    out = []
    p = 2 + 2 * N
    for _ in range(Q):
        t = data[p]
        l = data[p + 1] - 1 + size
        r = data[p + 2] + size
        for i in range(LOG, 0, -1):
            if l >> i << i != l:
                push(l >> i)
            if r >> i << i != r:
                push(r - 1 >> i)
        a, b = l, r
        if t == 3:
            s = 0
            while l < r:
                if l & 1:
                    s += AB[l]
                    l += 1
                if r & 1:
                    r -= 1
                    s += AB[r]
                l >>= 1
                r >>= 1
            out.append(s % MOD)
            p += 3
        else:
            x = data[p + 3]
            x, y = (x, 0) if t == 1 else (0, x)
            while l < r:
                if l & 1:
                    apply(l, x, y)
                    l += 1
                if r & 1:
                    r -= 1
                    apply(r, x, y)
                l >>= 1
                r >>= 1
            for i in range(1, LOG + 1):
                for v in {a >> i if a >> i << i != a else 0, b - 1 >> i if b >> i << i != b else 0}:
                    if v:
                        A[v] = (A[2 * v] + A[2 * v + 1]) % MOD
                        B[v] = (B[2 * v] + B[2 * v + 1]) % MOD
                        AB[v] = (AB[2 * v] + AB[2 * v + 1]) % MOD
            p += 4
    print("\n".join(map(str, out)))


main()
