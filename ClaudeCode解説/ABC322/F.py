import sys


def main():
    data = sys.stdin.buffer.read().split()
    N, Q = int(data[0]), int(data[1])
    S = data[2]
    size = 1
    log = 0
    while size < N:
        size *= 2
        log += 1
    length = [0] * (2 * size)
    # 数 c について、左から・右から・最大
    L = [[0] * (2 * size) for _ in range(2)]
    R = [[0] * (2 * size) for _ in range(2)]
    B = [[0] * (2 * size) for _ in range(2)]
    flip = bytearray(2 * size)
    for i in range(N):
        c = S[i] - 48
        length[size + i] = 1
        L[c][size + i] = R[c][size + i] = B[c][size + i] = 1

    def update(v):
        a, b = 2 * v, 2 * v + 1
        for c in (0, 1):
            Lc, Rc, Bc = L[c], R[c], B[c]
            Lc[v] = Lc[a] + (Lc[b] if Lc[a] == length[a] else 0)
            Rc[v] = Rc[b] + (Rc[a] if Rc[b] == length[b] else 0)
            Bc[v] = max(Bc[a], Bc[b], Rc[a] + Lc[b])

    def reverse(v):
        L[0][v], L[1][v] = L[1][v], L[0][v]
        R[0][v], R[1][v] = R[1][v], R[0][v]
        B[0][v], B[1][v] = B[1][v], B[0][v]
        flip[v] ^= 1

    def push(v):
        if flip[v]:
            reverse(2 * v)
            reverse(2 * v + 1)
            flip[v] = 0

    for v in range(size - 1, 0, -1):
        length[v] = length[2 * v] + length[2 * v + 1]
        update(v)
    out = []
    for q in range(3, 3 + 3 * Q, 3):
        l = int(data[q + 1]) - 1 + size
        r = int(data[q + 2]) + size
        for i in range(log, 0, -1):
            push(l >> i)
            push(r - 1 >> i)
        a, b = l, r
        left, right = [], []
        while a < b:
            if a & 1:
                left.append(a)
                a += 1
            if b & 1:
                b -= 1
                right.append(b)
            a >>= 1
            b >>= 1
        if data[q] == b"1":
            for v in left:
                reverse(v)
            for v in right:
                reverse(v)
            for i in range(1, log + 1):
                if l >> i << i != l:
                    update(l >> i)
                if r >> i << i != r:
                    update(r - 1 >> i)
        else:
            best = now = 0  # now = 今の右端から続く 1 の長さ
            L1, R1, B1 = L[1], R[1], B[1]
            for v in left + right[::-1]:
                best = max(best, B1[v], now + L1[v])
                now = now + length[v] if L1[v] == length[v] else R1[v]
            out.append(best)
    print("\n".join(map(str, out)))


main()
