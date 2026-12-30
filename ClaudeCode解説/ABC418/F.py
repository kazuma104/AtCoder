import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    fact = [1] * (N + 3)
    for i in range(1, N + 3):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 3)
    inv[N + 2] = pow(fact[N + 2], -1, MOD)
    for i in range(N + 2, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    # free[m] = m 個を自由に入れる方法（隣り合うコーヒーはだめ）
    free = [1, 2] + [0] * N
    for i in range(2, N + 1):
        free[i] = (free[i - 1] + free[i - 2]) % MOD

    def g(m, k):
        n = m - k + 1
        if k < 0 or n < k:
            return 0
        return fact[n] * inv[k] % MOD * inv[n - k] % MOD

    size = 1
    while size <= N:
        size *= 2
    # 2×2 行列の 4 つの数
    A = [1] * (2 * size)
    B = [0] * (2 * size)
    C = [0] * (2 * size)
    D = [1] * (2 * size)

    def put(i, a, b, c, d):
        v = i + size
        A[v], B[v], C[v], D[v] = a, b, c, d
        v >>= 1
        while v:
            l, r = 2 * v, 2 * v + 1
            a, b, c, d = A[l], B[l], C[l], D[l]
            e, f, x, y = A[r], B[r], C[r], D[r]
            A[v] = (a * e + b * x) % MOD
            B[v] = (a * f + b * y) % MOD
            C[v] = (c * e + d * x) % MOD
            D[v] = (c * f + d * y) % MOD
            v >>= 1

    # 条件のある場所を BIT で管理する（場所 i を i + 1 番目に置く）
    known = [False] * (N + 2)
    bit = [0] * (N + 2)

    def change(i, w):
        known[i] = w > 0
        i += 1
        while i < N + 2:
            bit[i] += w
            i += i & -i

    def before(i):  # i より前にある、条件の個数
        s = 0
        while i:
            s += bit[i]
            i &= i - 1
        return s

    def kth(k):  # k 番目（1 から）の条件の場所
        i = 0
        step = size
        while step:
            j = i + step
            if j < N + 2 and bit[j] < k:
                i = j
                k -= bit[j]
            step >>= 1
        return i

    change(0, 1)  # 0 番目までのコーヒーは 0 個
    total = 1
    a = [0] * (N + 1)

    def make(p, q):
        n, k = q - p, a[q] - a[p]
        put(q, g(n - 1, k), g(n - 2, k - 1), g(n - 2, k), g(n - 3, k - 1))

    out = []
    for i in range(2, 2 + 2 * Q, 2):
        x, y = data[i], data[i + 1]
        k = before(x)
        p = kth(k)
        if y < 0 and known[x]:
            change(x, -1)
            total -= 1
        elif y >= 0 and not known[x]:
            change(x, 1)
            total += 1
        k += known[x]
        q = kth(k + 1) if k < total else 0
        if y < 0:
            if A[x + size] != 1 or B[x + size] or C[x + size] or D[x + size] != 1:
                put(x, 1, 0, 0, 1)
                if q > 0:
                    make(p, q)
        else:
            a[x] = y
            make(p, x)
            if q > 0:
                make(x, q)
        last = kth(total)
        rest = N - last
        # 最後の条件の場所がコーヒーなら、次は紅茶
        s = free[rest - 1] if rest else 1
        out.append((A[1] * free[rest] + B[1] * s) % MOD)
    print("\n".join(map(str, out)))


main()
