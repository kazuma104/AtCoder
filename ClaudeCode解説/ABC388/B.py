N, D = map(int, input().split())
S = [tuple(map(int, input().split())) for _ in range(N)]
for k in range(1, D + 1):
    print(max(t * (l + k) for t, l in S))
