import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 2 * M, 2):
        graph[data[i]].append(data[i + 1])
    mark = [False] * (N + 1)  # 行ける頂点から、矢印が来ている
    mark[1] = True
    waiting = 1  # しるしがあって、まだ番号が大きすぎる頂点の個数
    reached = 0
    out = []
    for k in range(1, N + 1):
        if mark[k]:
            waiting -= 1
            stack = [k]
            reached += 1
            while stack:
                v = stack.pop()
                for u in graph[v]:
                    if not mark[u]:
                        mark[u] = True
                        if u <= k:
                            reached += 1
                            stack.append(u)
                        else:
                            waiting += 1
        out.append(waiting if reached == k else -1)
    print("\n".join(map(str, out)))


main()
