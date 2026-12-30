import sys
input = sys.stdin.readline


def main():
    N, M = map(int, input().split())
    graph = [[] for _ in range(N)]
    for _ in range(M):
        u, v = map(int, input().split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)
    black = [True] * N
    exact = []  # 条件ごとの、ちょうど d の距離の頂点
    for _ in range(int(input())):
        p, d = map(int, input().split())
        dist = [-1] * N
        dist[p - 1] = 0
        queue = [p - 1]
        just = []
        for v in queue:
            if dist[v] == d:
                just.append(v)
                continue  # これより遠くは調べなくてよい
            black[v] = False
            for u in graph[v]:
                if dist[u] < 0:
                    dist[u] = dist[v] + 1
                    queue.append(u)
        exact.append(just)
    if any(black) and all(any(black[v] for v in just) for just in exact):
        print("Yes")
        print("".join("1" if b else "0" for b in black))
    else:
        print("No")


main()
