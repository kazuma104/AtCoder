N, K = map(int, input().split())
print(*[a // K for a in map(int, input().split()) if a % K == 0])
