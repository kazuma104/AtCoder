from itertools import permutations

N = int(input())


def read_graph():
    edge = [[0] * N for _ in range(N)]
    for _ in range(int(input())):
        a, b = map(int, input().split())
        edge[a - 1][b - 1] = edge[b - 1][a - 1] = 1
    return edge


G = read_graph()
H = read_graph()
A = [[0] * N for _ in range(N)]
for i in range(N - 1):
    for j, a in enumerate(map(int, input().split()), i + 1):
        A[i][j] = A[j][i] = a
best = 10**9
for p in permutations(range(N)):
    cost = 0
    for i in range(N):
        for j in range(i):
            if G[i][j] != H[p[i]][p[j]]:
                cost += A[p[i]][p[j]]
    best = min(best, cost)
print(best)
