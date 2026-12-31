N = int(input())
deg = [0] * (N + 1)
for _ in range(N - 1):
    a, b = map(int, input().split())
    deg[a] += 1
    deg[b] += 1
print("Yes" if max(deg) == N - 1 else "No")
