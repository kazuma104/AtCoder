N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
print("Yes" if all(B[A[i] - 1] == i + 1 for i in range(N)) else "No")
