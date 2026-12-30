import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    height = N.bit_length()
    size = 1 << height
    s = [0] * (2 * size)
    q = [0] * (2 * size)
    plus = [0] * (2 * size)
    half = (MOD + 1) // 2
    out = []
    for i in range(2, 2 + 3 * Q, 3):
        l, r, a = data[i] - 1 + size, data[i + 1] + size, data[i + 2]
        # 両はしの上にある区間の情報を、下へ伝える
        for h in range(height, 0, -1):
            n = 1 << (h - 1)
            for v in (l >> h, (r - 1) >> h):
                x = plus[v]
                if x:
                    for u in (2 * v, 2 * v + 1):
                        q[u] = (q[u] + 2 * x * s[u] + x * x % 998244353 * n) % 998244353
                        s[u] = (s[u] + x * n) % 998244353
                        plus[u] = (plus[u] + x) % 998244353
                    plus[v] = 0
        total = square = 0
        x, y = l, r
        n = 1
        a %= MOD
        while x < y:
            for v in ((x,) if x & 1 else ()) + ((y - 1,) if y & 1 else ()):
                q[v] = (q[v] + 2 * a * s[v] + a * a % 998244353 * n) % 998244353
                s[v] = (s[v] + a * n) % 998244353
                plus[v] = (plus[v] + a) % 998244353
                total += s[v]
                square += q[v]
            x = (x + 1) >> 1
            y >>= 1
            n *= 2
        for h in range(1, height + 1):
            for v in (l >> h, (r - 1) >> h):
                if plus[v] == 0:
                    s[v] = (s[2 * v] + s[2 * v + 1]) % 998244353
                    q[v] = (q[2 * v] + q[2 * v + 1]) % 998244353
        total %= MOD
        out.append((total * total - square) % MOD * half % MOD)
    print("\n".join(map(str, out)))


main()
