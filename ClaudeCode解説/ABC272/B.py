from itertools import combinations

N, M = map(int, input().split())
met = set()
for _ in range(M):
    x = list(map(int, input().split()))[1:]
    met |= set(combinations(x, 2))
print("Yes" if len(met) == N * (N - 1) // 2 else "No")
