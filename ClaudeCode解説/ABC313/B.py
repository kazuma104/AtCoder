N, M = map(int, input().split())
rest = set(range(1, N + 1))
for _ in range(M):
    a, b = map(int, input().split())
    rest.discard(b)
print(rest.pop() if len(rest) == 1 else -1)
