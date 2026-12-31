N = int(input())
A = input().split()
print("Yes" if any(A[i] == A[i + 1] == A[i + 2] for i in range(N - 2)) else "No")
