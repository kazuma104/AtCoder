N, M = map(int, input().split())
A = list(map(int, input().split()))
print(sum(A[int(b) - 1] for b in input().split()))
