A = []
for _ in range(3):
    A += map(int, input().split())
N = int(input())
B = {int(input()) for _ in range(N)}
lines = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
         (0, 3, 6), (1, 4, 7), (2, 5, 8),
         (0, 4, 8), (2, 4, 6)]
print("Yes" if any(all(A[i] in B for i in line) for line in lines) else "No")
