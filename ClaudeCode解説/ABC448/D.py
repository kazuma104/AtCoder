import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[:N + 1]
    graph = [[] for _ in range(N + 1)]
    for i in range(N + 1, 3 * N - 1, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    ans = [None] * (N + 1)
    ans[0] = False
    on_path = set()
    stack = [(1, 0)]
    while stack:
        v, parent = stack.pop()
        if v < 0:  # 頂点 -v から出る
            on_path.discard(A[-v])
            continue
        if ans[parent] or A[v] in on_path:
            ans[v] = True
        else:
            ans[v] = False
            on_path.add(A[v])
            stack.append((-v, 0))
        for u in graph[v]:
            if u != parent:
                stack.append((u, v))
    print("\n".join(["Yes" if x else "No" for x in ans[1:]]))


main()
