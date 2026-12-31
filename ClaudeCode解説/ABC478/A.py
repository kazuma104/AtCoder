N, M = map(int, input().split())
for i in range(N):
    print(M // N + (i < M % N))
