import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, K = data[p], data[p + 1]
        p += 2
        graph = [[] for _ in range(N + 1)]
        for i in range(p, p + 2 * N - 2, 2):
            u, v = data[i], data[i + 1]
            graph[u].append(v)
            graph[v].append(u)
        p += 2 * N - 2
        C = [0] + data[p:p + K]
        p += K
        root = 1
        while N > 2 and len(graph[root]) == 1:
            root += 1
        # 葉を、深さ優先探索の順に並べる
        leaves = []
        stack = [(root, 0)]
        while stack:
            v, parent = stack.pop()
            if len(graph[v]) == 1:
                leaves.append(v)
            for u in graph[v]:
                if u != parent:
                    stack.append((u, v))
        rest = len(leaves)
        used = []  # (色, 個数)
        for i in range(1, K + 1):
            if rest > 0 and C[i] >= 2:
                m = max(2, min(rest, C[i]))
                used.append((i, m))
                rest -= m
        if rest > 0:
            out.append("-1")
            continue
        if rest < 0:
            leaves.append(root)
        line = [i for i, m in used]
        for i, m in used:
            line += [i] * (m - 1)
        ans = [0] * (N + 1)
        for v, i in zip(leaves, line):
            ans[v] = i
            C[i] -= 1
        i = 1
        for v in range(1, N + 1):
            if ans[v] == 0:
                while C[i] == 0:
                    i += 1
                ans[v] = i
                C[i] -= 1
        out.append(" ".join(map(str, ans[1:])))
    print("\n".join(out))


main()
