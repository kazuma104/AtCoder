import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    Q = data[0]
    after = [-1] * (Q + 2)  # after[-1] は、いつも -1
    out = []
    p = 1
    for i in range(1, Q + 1):
        if data[p] == 1:
            x = data[p + 1]
            p += 2
            after[i] = after[x]
            after[x] = i
        else:
            x, y = data[p + 1], data[p + 2]
            p += 3
            a, b = after[x], after[y]
            s = t = 0
            while True:
                if a == y:  # x が前
                    out.append(s)
                    after[x] = y
                    break
                if b == x:  # y が前
                    out.append(t)
                    after[y] = x
                    break
                if a >= 0:
                    s += a
                    a = after[a]
                if b >= 0:
                    t += b
                    b = after[b]
    print("\n".join(map(str, out)))


main()
