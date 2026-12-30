N = int(input())
A = list(map(int, input().split()))
half = len(A) // 2
loser = min(max(A[:half]), max(A[half:]))
print(A.index(loser) + 1)
