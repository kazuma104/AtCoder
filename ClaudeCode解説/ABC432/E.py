import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    V = 500001  # 値 a を、場所 a + 1 に置く
    count = [0] * (V + 1)
    total = [0] * (V + 1)
    for a in A:
        count[a + 1] += 1
        total[a + 1] += a
    for i in range(1, V + 1):
        j = i + (i & -i)
        if j <= V:
            count[j] += count[i]
            total[j] += total[i]
    out = []
    for q in range(2 + N, 2 + N + 3 * Q, 3):
        kind, l, r = data[q], data[q + 1], data[q + 2]
        if kind == 1:
            x, y = l - 1, r
            i = A[x] + 1
            while i <= V:
                count[i] -= 1
                total[i] -= A[x]
                i += i & -i
            A[x] = y
            i = y + 1
            while i <= V:
                count[i] += 1
                total[i] += y
                i += i & -i
        elif l >= r:
            out.append(l * N)
        else:
            c1 = s1 = c2 = s2 = 0
            i = l + 1
            while i:
                c1 += count[i]
                s1 += total[i]
                i &= i - 1
            i = r + 1
            while i:
                c2 += count[i]
                s2 += total[i]
                i &= i - 1
            out.append(l * c1 + s2 - s1 + r * (N - c2))
    print("\n".join(map(str, out)))


main()
