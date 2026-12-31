N, L = map(int, input().split())
A = [L + i for i in range(N)]
print(sum(A) - min(A, key=abs))
