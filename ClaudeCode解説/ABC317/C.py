from functools import lru_cache

N, M = map(int, input().split())
road = [{} for _ in range(N)]
for _ in range(M):
    a, b, c = map(int, input().split())
    road[a - 1][b - 1] = c
    road[b - 1][a - 1] = c


@lru_cache(maxsize=None)
def longest(v, visited):  # 街 v から、まだ訪れていない街だけを通る最長
    best = 0
    for u, c in road[v].items():
        if not visited >> u & 1:
            best = max(best, c + longest(u, visited | 1 << u))
    return best


print(max(longest(v, 1 << v) for v in range(N)))
