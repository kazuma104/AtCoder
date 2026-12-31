import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    U = data[1]
    c = [0] * (U + 1)
    for b in data[2:]:
        c[b] += 1
    omega = [0] * (U + 1)  # 素因数の個数
    for p in range(2, U + 1):
        if omega[p] == 0:
            q = p
            while q <= U:
                for m in range(q, U + 1, q):
                    omega[m] += 1
                q *= p
    # H(n) = Ω(n) G(n)
    H = [omega[n] * c[n] for n in range(U + 1)]
    for b in range(2, U // 2 + 1):
        h = H[b] = H[b] % MOD
        if h:
            for a in range(2, U // b + 1):
                if c[a]:
                    H[a * b] = (H[a * b] + c[a] * h) % MOD
    inverse = [0] + [pow(i, -1, MOD) for i in range(1, 21)]
    G = [H[n] * inverse[omega[n]] % MOD for n in range(U + 1)]
    f = G[:]
    for d in range(2, 20):
        phi = 0
        for i in range(1, d + 1):
            x, y = i, d
            while y:
                x, y = y, x % y
            if x == 1:
                phi += 1
        w = phi * inverse[d] % MOD
        y = 2
        while y**d <= U:
            f[y**d] = (f[y**d] + w * G[y]) % MOD
            y += 1
    print(*f[2:])


main()
