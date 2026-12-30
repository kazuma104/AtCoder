import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    ax, ay, bx, by = map(int, data[1:5])
    W = N + 2
    INF = 10**9
    dist = [0] * W  # 壁は 0（いつも「d 以下」なので止まる）
    for row in data[5:]:
        dist.append(0)
        dist += [INF if c == "." else 0 for c in row]
        dist.append(0)
    dist += [0] * W

    goal = bx * W + by
    now = [ax * W + ay]
    dist[now[0]] = 0
    d = 0
    while now and dist[goal] == INF:
        d += 1
        following = []
        for v in now:
            for step in (W + 1, W - 1, -W + 1, -W - 1):
                to = v + step
                while dist[to] >= d:
                    if dist[to] > d:  # まだ着いていない
                        dist[to] = d
                        following.append(to)
                    to += step
        now = following
    print(dist[goal] if dist[goal] < INF else -1)


main()
