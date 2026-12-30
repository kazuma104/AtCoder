import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    intervals = list(zip(data[1::2], data[2::2]))
    TOP = 10**9
    points = {1}
    for L, R in intervals:
        points.add(L + 1)
        points.add(R)
        points.add(R + 1)
    points = sorted(points)  # 範囲の始まりと終わりになる r
    number = {x: i for i, x in enumerate(points)}
    size = 1
    while size < len(points):
        size *= 2
    total = [0] * (2 * size)
    INF = 1 << 30
    top = [0] * (2 * size)  # 累積和の最大
    for i in range(size):
        if i >= len(points) or points[i] > TOP:
            top[size + i] = -INF  # 使えない r
    events = []
    for L, R in intervals:
        a, b, c = number[L + 1], number[R], number[R + 1]
        if L >= 1:
            total[size + a] += 1  # l = 0 のとき、r は L+1 から R-1
            total[size + b] -= 1
            events.append((L, a, -1))
            events.append((L, b, 1))
        if L + 1 < R:
            events.append((L + 1, c, 1))
            events.append((R, c, -1))
    for i in range(len(points)):
        if points[i] <= TOP:
            top[size + i] = total[size + i]
    for v in range(size - 1, 0, -1):
        total[v] = total[2 * v] + total[2 * v + 1]
        top[v] = max(top[2 * v], total[2 * v] + top[2 * v + 1])

    def leftmost():
        v = 1
        while v < size:
            v = 2 * v if top[v] == top[2 * v] else 2 * v + 1
        return points[v - size]

    best, ans = 0, (0, 1)
    if top[1] > 0:
        best, ans = top[1], (0, leftmost())
    events.sort()
    for k, (l, i, x) in enumerate(events):
        v = size + i
        total[v] += x
        if top[v] > -INF // 2:
            top[v] += x
        v >>= 1
        while v:
            a, b = top[2 * v], total[2 * v] + top[2 * v + 1]
            total[v] = total[2 * v] + total[2 * v + 1]
            top[v] = a if a > b else b
            v >>= 1
        if k + 1 == len(events) or events[k + 1][0] != l:  # この l の分が終わった
            if top[1] > best:
                best, ans = top[1], (l, leftmost())
    print(*ans)


main()
