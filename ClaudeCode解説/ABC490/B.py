N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
print(max(sum(A[i] == B[i - k] for i in range(N)) for k in range(N)))
