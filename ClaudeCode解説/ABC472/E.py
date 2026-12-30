import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, M = data[p], data[p + 1]
        p += 2
        graph = [[] for _ in range(N + 1)]
        for i in range(p, p + 2 * M, 2):
            graph[data[i]].append(data[i + 1])
            graph[data[i + 1]].append(data[i])
        depth = [-1] * (N + 1)
        parent = [0] * (N + 1)
        depth[1] = 0
        queue = [1]
        for v in queue:
            for u in graph[v]:
                if depth[u] < 0:
                    depth[u] = depth[v] + 1
                    parent[u] = v
                    queue.append(u)
        for i in range(p, p + 2 * M, 2):
            u, v = data[i], data[i + 1]
            if depth[u] == depth[v]:
                left, right = [u], [v]
                while u != v:
                    u, v = parent[u], parent[v]
                    left.append(u)
                    right.append(v)
                right.pop()  # 合った頂点は 1 回だけ
                cycle = left + right[::-1]
                out.append(str(len(cycle)))
                out.append(" ".join(map(str, cycle)))
                break
        else:
            out.append("-1")
        p += 2 * M
    print("\n".join(out))


main()
