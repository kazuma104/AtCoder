N, M = map(int, input().split())
A = set(map(int, input().split()))
for _ in range(M):
    x, y = map(int, input().split())
    A.remove(x)
    A.add(y)
print(*sorted(A))
