import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    B = data[2 + N:2 + 2 * N]
    p = 2 + 2 * N
    # (B, 組の番号) を 1 つの数にして、B の大きい順に並べる
    items = [(b << 20) + i for i, b in enumerate(B)]
    for q in range(Q):
        if data[p + 3 * q] == 2:
            items.append((data[p + 3 * q + 2] << 20) + N + q)
    items.sort(reverse=True)
    place = [0] * (N + Q)
    for k, x in enumerate(items):
        place[x & 1048575] = k
    size = 1 << len(items).bit_length()
    s = [0] * (2 * size)
    best = [0] * (2 * size)
    for i in range(N):
        s[size + place[i]] = A[i]
        best[size + place[i]] = A[i] + B[i]
    for v in range(size - 1, 0, -1):
        s[v] = s[2 * v] + s[2 * v + 1]
        best[v] = max(best[2 * v], s[2 * v] + best[2 * v + 1])

    def update(k, a, b):
        v = size + k
        s[v] = a
        best[v] = b
        v >>= 1
        while v:
            l = 2 * v
            x = s[l]
            s[v] = x + s[l + 1]
            y, z = best[l], x + best[l + 1]
            best[v] = y if y > z else z
            v >>= 1

    now = list(range(N))  # メールごとの、今の組の番号
    out = []
    for q in range(Q):
        kind, i, x = data[p + 3 * q:p + 3 * q + 3]
        i -= 1
        if kind == 1:
            A[i] = x
        else:
            update(place[now[i]], 0, 0)
            B[i] = x
            now[i] = N + q
        update(place[now[i]], A[i], A[i] + B[i])
        out.append(best[1])
    print("\n".join(map(str, out)))


main()
