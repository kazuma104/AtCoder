A = list(map(int, input().split()))
K = int(input())
m = max(A)
print(sum(A) - m + m * 2**K)
