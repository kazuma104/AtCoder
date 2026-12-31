from itertools import combinations

N, K = map(int, input().split())
most = (N - 1) * (N - 2) // 2

if K > most:
    print(-1)
else:
    edges = [(1, v) for v in range(2, N + 1)]  # 星の形
    pairs = list(combinations(range(2, N + 1), 2))
    edges += pairs[:most - K]
    print(len(edges))
    for u, v in edges:
        print(u, v)
