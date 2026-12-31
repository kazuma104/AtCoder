N = int(input())
A = list(map(int, input().split()))
K = int(input())
print(sum(K <= a for a in A))
