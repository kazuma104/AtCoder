import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    size = 1
    while size < N:
        size *= 2
    LOW = -(1 << 60)
    T1, T2, T3, T4 = [[LOW] * (2 * size) for _ in range(4)]
    for i in range(N):
        x, y = data[2 + 2 * i], data[3 + 2 * i]
        T1[size + i] = x + y
        T2[size + i] = -x - y
        T3[size + i] = x - y
        T4[size + i] = y - x
    for v in range(size - 1, 0, -1):
        T1[v] = max(T1[2 * v], T1[2 * v + 1])
        T2[v] = max(T2[2 * v], T2[2 * v + 1])
        T3[v] = max(T3[2 * v], T3[2 * v + 1])
        T4[v] = max(T4[2 * v], T4[2 * v + 1])
    out = []
    p = 2 + 2 * N
    for _ in range(Q):
        if data[p] == 1:
            v, x, y = data[p + 1] - 1 + size, data[p + 2], data[p + 3]
            p += 4
            for T, w in ((T1, x + y), (T2, -x - y), (T3, x - y), (T4, y - x)):
                u = v
                T[u] = w
                while u > 1:
                    u >>= 1
                    T[u] = max(T[2 * u], T[2 * u + 1])
        else:
            l, r = data[p + 1] - 1 + size, data[p + 2] + size
            x, y = data[p + 3], data[p + 4]
            p += 5
            best = 0
            for T, w in ((T1, x + y), (T2, -x - y), (T3, x - y), (T4, y - x)):
                a, b = l, r
                m = LOW
                while a < b:
                    if a & 1:
                        m = max(m, T[a])
                        a += 1
                    if b & 1:
                        b -= 1
                        m = max(m, T[b])
                    a >>= 1
                    b >>= 1
                best = max(best, m - w)
            out.append(best)
    print("\n".join(map(str, out)))


main()
