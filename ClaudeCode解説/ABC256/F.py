import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = [0] + data[2:2 + N]
    MOD = 998244353
    bit0 = [0] * (N + 1)  # A_i
    bit1 = [0] * (N + 1)  # i × A_i
    bit2 = [0] * (N + 1)  # i² × A_i

    def add(i, a):
        p, q, r = a, a * i % MOD, a * i % MOD * i % MOD
        while i <= N:
            bit0[i] += p
            bit1[i] += q
            bit2[i] += r
            i += i & -i

    for i in range(1, N + 1):
        add(i, A[i])
    half = (MOD + 1) // 2
    pos = 2 + N
    out = []
    for _ in range(Q):
        if data[pos] == 1:
            x, v = data[pos + 1], data[pos + 2]
            pos += 3
            add(x, v - A[x])
            A[x] = v
        else:
            x = data[pos + 1]
            pos += 2
            p = q = r = 0
            i = x
            while i > 0:
                p += bit0[i]
                q += bit1[i]
                r += bit2[i]
                i -= i & -i
            total = (x + 1) * (x + 2) * (p % MOD) - (2 * x + 3) * (q % MOD) + r
            out.append(total % MOD * half % MOD)
    print("\n".join(map(str, out)))


main()
