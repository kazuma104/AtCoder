import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    SIZE = 10**5 + 2
    events = [[] for _ in range(SIZE)]  # x ごとの、高さの変化
    pos = 1
    for _ in range(data[0]):
        m = data[pos]
        points = data[pos + 1:pos + 1 + 2 * m]
        pos += 1 + 2 * m
        # 縦の辺 (x, 始まりの y, 終わりの y)
        edges = [(points[i], points[i + 1], points[i + 3]) for i in range(0, 2 * m, 4)]
        x, a, b = min(edges)  # 一番左の辺
        up = a < b
        for x, a, b in edges:
            sign = 1 if (a < b) == up else -1
            events[x].append((min(a, b), sign))
            events[x].append((max(a, b), -sign))

    Q = data[pos]
    pos += 1
    asks = [[] for _ in range(SIZE)]
    for i in range(Q):
        asks[data[pos + 2 * i]].append((data[pos + 2 * i + 1], i))

    tree = [0] * (SIZE + 1)
    ans = [0] * Q
    for x in range(SIZE):
        for y, v in events[x]:
            y += 1
            while y <= SIZE:
                tree[y] += v
                y += y & -y
        for y, i in asks[x]:
            y += 1
            total = 0
            while y > 0:
                total += tree[y]
                y -= y & -y
            ans[i] = total
    print("\n".join(map(str, ans)))


main()
