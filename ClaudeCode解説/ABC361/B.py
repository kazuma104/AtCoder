A = list(map(int, input().split()))
B = list(map(int, input().split()))
print("Yes" if all(max(A[i], B[i]) < min(A[i + 3], B[i + 3]) for i in range(3)) else "No")
