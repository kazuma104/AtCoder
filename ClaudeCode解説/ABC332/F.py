import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    MOD = 998244353
    inv = [0, 1] + [0] * N
    for i in range(2, N + 1):
        inv[i] = MOD - MOD // i * inv[MOD % i] % MOD
    size, log = 1, 0
    while size < N:
        size *= 2
        log += 1
    mul = [1] * (2 * size)
    add = [0] * (2 * size)

    def push(v):
        a, b = mul[v], add[v]
        if a != 1 or b != 0:
            for u in (2 * v, 2 * v + 1):
                mul[u] = mul[u] * a % MOD
                add[u] = (add[u] * a + b) % MOD
            mul[v], add[v] = 1, 0

    for q in range(2 + N, 2 + N + 3 * M, 3):
        l, r, x = data[q:q + 3]
        p = inv[r - l + 1]
        a = (1 - p) % MOD
        b = x * p % MOD
        l += size - 1
        r += size
        for i in range(log, 0, -1):
            push(l >> i)
            if l >> i != r - 1 >> i:
                push(r - 1 >> i)
        while l < r:
            if l & 1:
                mul[l] = mul[l] * a % MOD
                add[l] = (add[l] * a + b) % MOD
                l += 1
            if r & 1:
                r -= 1
                mul[r] = mul[r] * a % MOD
                add[r] = (add[r] * a + b) % MOD
            l >>= 1
            r >>= 1
    for v in range(1, size):
        push(v)
    print(*[(data[2 + i] * mul[size + i] + add[size + i]) % MOD for i in range(N)])


main()
