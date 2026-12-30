import sys


def main():
    data = sys.stdin.read().split()
    N, Q = int(data[0]), int(data[1])
    S = data[2]
    MOD = 998244353
    # 行列の上の 2 行 (a b c / d e f)
    table = {
        "0": (1, 1, 1, 0, 1, 0),
        "1": (1, 0, 0, 1, 1, 1),
        "?": (1, 1, 1, 1, 1, 1),
    }
    SIZE = 1
    while SIZE < N:
        SIZE *= 2
    tree = [(1, 0, 0, 0, 1, 0)] * (2 * SIZE)  # 何もしない行列
    for i, ch in enumerate(S):
        tree[SIZE + i] = table[ch]

    def combine(p, q):  # p の後に q を行う（行列の積 q × p）
        a, b, c, d, e, f = p
        g, h, i, j, k, l = q
        return ((g * a + h * d) % MOD, (g * b + h * e) % MOD, (g * c + h * f + i) % MOD,
                (j * a + k * d) % MOD, (j * b + k * e) % MOD, (j * c + k * f + l) % MOD)

    for i in range(SIZE - 1, 0, -1):
        tree[i] = combine(tree[2 * i], tree[2 * i + 1])
    out = []
    for t in range(Q):
        i = SIZE + int(data[3 + 2 * t]) - 1
        tree[i] = table[data[4 + 2 * t]]
        i >>= 1
        while i:
            tree[i] = combine(tree[2 * i], tree[2 * i + 1])
            i >>= 1
        out.append((tree[1][2] + tree[1][5]) % MOD)
    print("\n".join(map(str, out)))


main()
