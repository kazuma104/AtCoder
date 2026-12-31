N, M = map(int, input().split())
A = list(map(int, input().split()))
print("Yes" if sum(A) - M in A else "No")
