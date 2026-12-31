N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
for x, y in P:
    j = max(range(N), key=lambda k: (P[k][0] - x) ** 2 + (P[k][1] - y) ** 2)
    print(j + 1)
