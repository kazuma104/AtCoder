import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N, M, X, Y = data[p:p + 4]
        p += 4
        graph = [[] for _ in range(N + 1)]
        for i in range(p, p + 2 * M, 2):
            graph[data[i]].append(data[i + 1])
            graph[data[i + 1]].append(data[i])
        p += 2 * M
        for g in graph:
            g.sort()
        seen = [False] * (N + 1)
        seen[X] = True
        path = [X]
        place = [0] * (N + 1)  # 次に試す隣の番号
        while path[-1] != Y:
            v = path[-1]
            if place[v] == len(graph[v]):
                path.pop()  # 行き止まり
                continue
            u = graph[v][place[v]]
            place[v] += 1
            if not seen[u]:
                seen[u] = True
                path.append(u)
        print(*path)


main()
