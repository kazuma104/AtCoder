import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    MOD = 998244353
    cut = [set() for _ in range(N + 1)]
    for i in range(2, 2 + 2 * M, 2):
        u, v = data[i], data[i + 1]
        cut[u].add(v)
        cut[v].add(u)
    dist = [-1] * (N + 1)
    dist[1] = 0
    rest = list(range(2, N + 1))
    queue = [1]
    for v in queue:
        remain = []
        for u in rest:
            if u in cut[v]:
                remain.append(u)
            else:
                dist[u] = dist[v] + 1
                queue.append(u)
        rest = remain
        if not rest:
            break
    if dist[N] < 0:
        print(-1)
        return
    ways = [0] * (N + 1)
    ways[1] = 1
    total = [0] * (N + 1)  # 距離ごとの ways の合計
    total[0] = 1
    for v in queue[1:]:
        d = dist[v]
        x = total[d - 1]
        for u in cut[v]:
            if dist[u] == d - 1:
                x -= ways[u]
        ways[v] = x % MOD
        total[d] = (total[d] + ways[v]) % MOD
    print(ways[N])


main()
