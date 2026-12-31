import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    edges = sorted(zip(data[2::4], data[3::4], data[4::4], data[5::4]))
    NEG = -10**30
    P, Q = 0, 1  # 今の答え
    while True:
        best = [NEG] * (N + 1)
        beauty = [0] * (N + 1)  # 最大の道の、美しさとコスト
        cost = [0] * (N + 1)
        best[1] = 0
        for u, v, b, c in edges:
            if best[u] > NEG:
                x = best[u] + b * Q - c * P
                if x > best[v]:
                    best[v] = x
                    beauty[v] = beauty[u] + b
                    cost[v] = cost[u] + c
        if best[N] <= 0:
            break
        P, Q = beauty[N], cost[N]
    print(f"{P / Q:.15f}")


main()
