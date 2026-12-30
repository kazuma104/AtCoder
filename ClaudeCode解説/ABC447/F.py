import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N = data[p]
        graph = [[] for _ in range(N + 1)]
        for i in range(p + 1, p + 2 * N - 1, 2):
            a, b = data[i], data[i + 1]
            graph[a].append(b)
            graph[b].append(a)
        p += 2 * N - 1
        parent = [0] * (N + 1)
        order = [1]
        for v in order:
            for u in graph[v]:
                if u != parent[v]:
                    parent[u] = v
                    order.append(u)
        first = [0] * (N + 1)  # 子の down の 1 番目
        second = [0] * (N + 1)
        ans = 1
        for v in reversed(order):
            d = len(graph[v])
            if d <= 2:
                continue
            if d == 3:
                down = 1
                ans = max(ans, 1 + first[v])
            else:
                down = 1 + first[v]
                ans = max(ans, 1 + first[v] + second[v])
            q = parent[v]
            if down > first[q]:
                first[q], second[q] = down, first[q]
            elif down > second[q]:
                second[q] = down
        out.append(ans)
    print("\n".join(map(str, out)))


main()
