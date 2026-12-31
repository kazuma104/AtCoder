N, R = map(int, input().split())
for _ in range(N):
    D, A = map(int, input().split())
    low, high = (1600, 2799) if D == 1 else (1200, 2399)
    if low <= R <= high:
        R += A
print(R)
