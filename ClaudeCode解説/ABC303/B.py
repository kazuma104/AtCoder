N, M = map(int, input().split())
s = set()
for _ in range(M):
    a = list(map(int, input().split()))
    for i in range(N - 1):
        s.add((min(a[i], a[i + 1]), max(a[i], a[i + 1])))
print(N * (N - 1) // 2 - len(s))
