import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:1 + 2 * N:2]
    B = data[2:2 + 2 * N:2]
    pos = 1 + 2 * N
    queries = []
    scores = set(A)
    for _ in range(data[pos]):
        pos += 1
        if data[pos] == 3:
            queries.append((3, data[pos + 1], 0))
            pos += 1
        else:
            queries.append((data[pos], data[pos + 1] - 1, data[pos + 2]))
            if data[pos] == 1:
                scores.add(data[pos + 2])
            pos += 2
    score = [0] + sorted(scores, reverse=True)
    number = {a: i for i, a in enumerate(score) if i > 0}
    size = len(score) - 1
    count = [0] * (size + 1)
    total = [0] * (size + 1)
    everything = 0

    def add(a, b):  # 得点 a のカードを b 枚増やす
        nonlocal everything
        everything += b
        i = number[a]
        while i <= size:
            count[i] += b
            total[i] += a * b
            i += i & -i

    for a, b in zip(A, B):
        add(a, b)
    out = []
    top = 1 << size.bit_length()
    for t, x, y in queries:
        if t == 1:
            add(A[x], -B[x])
            A[x] = y
            add(y, B[x])
        elif t == 2:
            add(A[x], y - B[x])
            B[x] = y
        elif everything < x:
            out.append(-1)
        else:
            place = 0
            s = 0
            step = top
            while step:
                i = place + step
                if i <= size and count[i] <= x:
                    place = i
                    x -= count[i]
                    s += total[i]
                step >>= 1
            if x > 0:  # 残りは次の得点から
                s += x * score[place + 1]
            out.append(s)
    print("\n".join(map(str, out)))


main()
