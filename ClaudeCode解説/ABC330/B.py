N, L, R = map(int, input().split())
print(*[min(max(a, L), R) for a in map(int, input().split())])
