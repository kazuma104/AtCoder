L, H = map(int, input().split())
N = int(input())
for _ in range(N):
    A = int(input())
    if A > H:
        print(-1)
    else:
        print(max(0, L - A))
