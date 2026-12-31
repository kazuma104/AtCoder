import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    SIZE = 1
    while SIZE < N:
        SIZE *= 2
    total = [0] * (2 * SIZE)
    same = [0] * (2 * SIZE)  # 全部同じならその値、違うなら -1
    for i in range(N):
        total[SIZE + i] = same[SIZE + i] = data[2 + i]
    for i in range(SIZE - 1, 0, -1):
        a, b = 2 * i, 2 * i + 1
        total[i] = total[a] + total[b]
        same[i] = same[a] if same[a] == same[b] else -1

    def push(i, half):  # 全部同じ値であることを子に伝える
        x = same[i]
        if x >= 0:
            same[2 * i] = same[2 * i + 1] = x
            total[2 * i] = total[2 * i + 1] = x * half

    def pull(i):
        a = 2 * i
        total[i] = total[a] + total[a + 1]
        same[i] = same[a] if same[a] == same[a + 1] else -1

    def divide(i, l, r, L, R, x):
        if L <= l and r <= R and same[i] >= 0:
            same[i] //= x
            total[i] = same[i] * (r - l)
            return
        m = (l + r) // 2
        push(i, m - l)
        if L < m:
            divide(2 * i, l, m, L, R, x)
        if m < R:
            divide(2 * i + 1, m, r, L, R, x)
        pull(i)

    def assign(i, l, r, L, R, y):
        if L <= l and r <= R:
            same[i] = y
            total[i] = y * (r - l)
            return
        m = (l + r) // 2
        push(i, m - l)
        if L < m:
            assign(2 * i, l, m, L, R, y)
        if m < R:
            assign(2 * i + 1, m, r, L, R, y)
        pull(i)

    def get(i, l, r, L, R):
        if L <= l and r <= R:
            return total[i]
        if same[i] >= 0:
            return same[i] * (min(r, R) - max(l, L))
        m = (l + r) // 2
        s = 0
        if L < m:
            s += get(2 * i, l, m, L, R)
        if m < R:
            s += get(2 * i + 1, m, r, L, R)
        return s

    pos = 2 + N
    out = []
    for _ in range(Q):
        t, L, R = data[pos], data[pos + 1] - 1, data[pos + 2]
        pos += 3
        if t == 3:
            out.append(get(1, 0, SIZE, L, R))
        else:
            if t == 1:
                divide(1, 0, SIZE, L, R, data[pos])
            else:
                assign(1, 0, SIZE, L, R, data[pos])
            pos += 1
    print("\n".join(map(str, out)))


main()
