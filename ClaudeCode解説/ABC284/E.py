import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(M):
        u, v = data[2 + 2 * i], data[3 + 2 * i]
        graph[u].append(v)
        graph[v].append(u)
    LIMIT = 10**6
    using = [False] * (N + 1)
    count = 0
    stack = [1]
    while stack:
        v = stack.pop()
        if v < 0:  # もどるとき
            using[-v] = False
            continue
        count += 1
        if count == LIMIT:
            break
        using[v] = True
        stack.append(-v)
        for u in graph[v]:
            if not using[u]:
                stack.append(u)
    print(count)


main()
