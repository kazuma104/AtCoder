N = int(input())
for _ in range(N):
    A = input().split()
    print(*[j + 1 for j in range(N) if A[j] == "1"])
