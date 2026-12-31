N = int(input())
T = list(map(int, input().split()))
total = sum(T)
M = int(input())
for _ in range(M):
    P, X = map(int, input().split())
    print(total - T[P - 1] + X)
