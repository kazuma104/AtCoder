import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        a, b = data[i], data[i + 1]
        graph[a].append(b)
        graph[b].append(a)
    Q = data[2 * N - 1]
    queries = [[] for _ in range(N + 1)]
    for q in range(Q):
        queries[data[2 * N + 2 * q]].append((data[2 * N + 1 + 2 * q], q))
    ans = [-1] * Q

    def search(root):  # 深さ優先探索。一番遠い頂点を返す
        depth = [-1] * (N + 1)
        depth[root] = 0
        path = [0] * (N + 1)
        stack = [root]
        far = root
        while stack:
            v = stack.pop()
            d = depth[v]
            path[d] = v  # これより浅い所は、v の先祖が入っている
            if d > depth[far]:
                far = v
            for k, q in queries[v]:
                if k <= d:
                    ans[q] = path[d - k]
            for to in graph[v]:
                if depth[to] < 0:
                    depth[to] = d + 1
                    stack.append(to)
        return far

    a = search(1)  # ここで見つかった答えも正しい
    b = search(a)
    search(b)
    print("\n".join(map(str, ans)))


main()
