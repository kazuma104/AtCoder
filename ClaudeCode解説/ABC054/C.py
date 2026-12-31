from itertools import permutations

N, M = map(int, input().split())
connected = [[False] * (N + 1) for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    connected[a][b] = connected[b][a] = True

count = 0
for order in permutations(range(2, N + 1)):
    route = (1,) + order
    if all(connected[p][q] for p, q in zip(route, route[1:])):
        count += 1
print(count)
