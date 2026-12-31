import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    MOD = 998244353
    D = data[2::3]
    L = data[3::3]
    R = [r + 1 for r in data[4::3]]
    points = sorted(set(L + R))
    index = {p: i for i, p in enumerate(points)}
    n = max(1, len(points) - 1)
    LOG = (n - 1).bit_length()
    SIZE = 1 << LOG
    weight = [0] * (2 * SIZE)  # 木の番号の合計
    value = [0] * (2 * SIZE)  # 番号 × 最後の日 の合計
    lazy = [-1] * (2 * SIZE)
    for k in range(len(points) - 1):
        a, b = points[k], points[k + 1]
        weight[SIZE + k] = (a + b - 1) * (b - a) // 2 % MOD
    for i in range(SIZE - 1, 0, -1):
        weight[i] = (weight[2 * i] + weight[2 * i + 1]) % MOD

    def push(i):  # 予定を子に伝える
        x = lazy[i]
        if x >= 0:
            a = 2 * i
            value[a] = weight[a] * x % MOD
            lazy[a] = x
            a += 1
            value[a] = weight[a] * x % MOD
            lazy[a] = x
            lazy[i] = -1

    out = []
    for q in range(Q):
        d = D[q] % MOD
        first = SIZE + index[L[q]]
        last = SIZE + index[R[q]] - 1
        for h in range(LOG, 0, -1):
            push(first >> h)
            if first >> h != last >> h:
                push(last >> h)
        l, r = first, last + 1
        total = 0  # D × 番号 − 番号 × 最後の日
        while l < r:
            if l & 1:
                x = weight[l] * d % MOD
                total += x - value[l]
                value[l] = x
                lazy[l] = d
                l += 1
            if r & 1:
                r -= 1
                x = weight[r] * d % MOD
                total += x - value[r]
                value[r] = x
                lazy[r] = d
            l >>= 1
            r >>= 1
        for h in range(1, LOG + 1):
            for i in (first >> h, last >> h):
                if lazy[i] < 0:
                    value[i] = (value[2 * i] + value[2 * i + 1]) % MOD
        out.append(total % MOD)
    print("\n".join(map(str, out)))


main()
