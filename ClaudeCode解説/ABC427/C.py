N, M = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(M)]
best = M
for s in range(1 << N):  # s の 2 進数の桁が、頂点の色
    count = 0
    for u, v in edges:
        if s >> (u - 1) & 1 == s >> (v - 1) & 1:
            count += 1
    best = min(best, count)
print(best)
