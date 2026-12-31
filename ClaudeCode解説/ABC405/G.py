import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    MOD = 998244353
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    p = 2 + N
    S = max(1, int(1.7 * N / Q**0.5))
    keys = []
    for q in range(Q):
        l, r = data[p + 3 * q] - 1, data[p + 3 * q + 1]
        b = l // S
        # かたまりごとに、R の向きを交互に変える
        keys.append((b << 38) | ((N - r if b & 1 else r) << 19) | q)
    keys.sort()
    n = N + 2
    fact = [1] * n
    for i in range(1, n):
        fact[i] = fact[i - 1] * i % 998244353
    inv = [1] * n  # inv[i] = 1 / i
    for i in range(2, n):
        inv[i] = (MOD - MOD // i) * inv[MOD % i] % 998244353
    inv_fact = [1] * n
    for i in range(1, n):
        inv_fact[i] = inv_fact[i - 1] * inv[i] % 998244353
    count = [0] * n
    blocks = (n >> 9) + 1
    product = [1] * blocks
    ans = [0] * Q
    # below[q] = 区間の中の、X 未満のものの個数を BIT で先に求める
    order = [[] for _ in range(N + 1)]
    for q in range(Q):
        order[data[p + 3 * q] - 1].append(~q)
        order[data[p + 3 * q + 1]].append(q)
    below = [0] * Q
    bit = [0] * n
    for i in range(N + 1):
        for q in order[i]:
            j = data[p + 3 * (q if q >= 0 else ~q) + 2] - 1
            m = 0
            while j:
                m += bit[j]
                j &= j - 1
            if q >= 0:
                below[q] += m
            else:
                below[~q] -= m
        if i < N:
            j = A[i]
            while j < n:
                bit[j] += 1
                j += j & -j
    left = right = 0  # 今の区間は [left, right)
    for key in keys:
        q = key & (1 << 19) - 1
        l, r, x = data[p + 3 * q] - 1, data[p + 3 * q + 1], data[p + 3 * q + 2]
        for i in range(left - 1, l - 1, -1):
            v = A[i]
            b = v >> 9
            c = count[v] = count[v] + 1
            product[b] = product[b] * inv[c] % 998244353
        for i in range(right, r):
            v = A[i]
            b = v >> 9
            c = count[v] = count[v] + 1
            product[b] = product[b] * inv[c] % 998244353
        for i in range(left, l):
            v = A[i]
            b = v >> 9
            c = count[v]
            count[v] = c - 1
            product[b] = product[b] * c % 998244353
        for i in range(r, right):
            v = A[i]
            b = v >> 9
            c = count[v]
            count[v] = c - 1
            product[b] = product[b] * c % 998244353
        left, right = l, r
        y = 1
        b = x >> 9
        for i in range(b):
            y = y * product[i] % 998244353
        for v in range(b << 9, x):
            c = count[v]
            if c > 1:
                y = y * inv_fact[c] % 998244353
        ans[q] = y * fact[below[q]] % 998244353
    print("\n".join(map(str, ans)))


main()
