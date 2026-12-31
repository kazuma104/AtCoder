import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    indegree = [0] * (N + 1)
    for i in range(M):
        x, y = data[2 + 2 * i], data[3 + 2 * i]
        graph[x].append(y)
        indegree[y] += 1
    ready = [v for v in range(1, N + 1) if indegree[v] == 0]
    A = [0] * (N + 1)
    for number in range(1, N + 1):
        if len(ready) != 1:
            print("No")
            return
        v = ready.pop()
        A[v] = number
        for u in graph[v]:
            indegree[u] -= 1
            if indegree[u] == 0:
                ready.append(u)
    print("Yes")
    print(*A[1:])


main()
