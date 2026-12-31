N = int(input())
G = [[] for _ in range(N + 1)]
for i in range(1, N + 1):
    k, *A = map(int, input().split())
    for a in A:
        G[a].append(i)
for g in G[1:]:
    print(len(g), *g)
