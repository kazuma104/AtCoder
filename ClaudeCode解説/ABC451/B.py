N, M = map(int, input().split())
d = [0] * (M + 1)
for _ in range(N):
    a, b = map(int, input().split())
    d[a] -= 1
    d[b] += 1
for x in d[1:]:
    print(x)
