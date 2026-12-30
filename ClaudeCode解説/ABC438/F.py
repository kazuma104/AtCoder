import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N)]
    for u, v in zip(data[1::2], data[2::2]):
        graph[u].append(v)
        graph[v].append(u)
    parent = [-1] * N
    order = [0]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    size = [1] * N
    for v in reversed(order[1:]):
        size[parent[v]] += size[v]
    ans = N * (N + 1) // 2 - sum(size[c] * (size[c] + 1) // 2 for c in graph[0])
    on_path = [False] * N
    on_path[0] = True
    ends = [0, 0]  # パスの両はし（0 は、まだ伸びていない）
    other = [N, N]  # はしが 0 のままのときに、反対のはしとして選べる頂点の数
    for v in range(1, N):
        if not on_path[v]:
            x = v
            last = v
            while not on_path[x]:
                on_path[x] = True
                last = x
                x = parent[x]
            if x == ends[0]:
                k = 0
            elif x == ends[1]:
                k = 1
            else:
                break
            if x == 0:  # 根から新しく伸びる。last は根の子
                other[1 - k] = N - size[last]
            ends[k] = v
        a = size[ends[0]] if ends[0] else other[0]
        b = size[ends[1]] if ends[1] else other[1]
        ans += a * b
    print(ans)


main()
