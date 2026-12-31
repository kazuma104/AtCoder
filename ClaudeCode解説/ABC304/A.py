N = int(input())
P = [input().split() for _ in range(N)]
k = min(range(N), key=lambda i: int(P[i][1]))
for i in range(N):
    print(P[(k + i) % N][0])
