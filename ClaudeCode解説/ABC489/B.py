N, M = map(int, input().split())
seen = set()
for _ in range(M):
    a, b = map(int, input().split())
    seen.add((min(a, b), max(a, b)))
print(len(seen))
